# Yöntem: Bir Pazarlama Planı Nasıl Hazırlanır

Kapsamlı bir pazarlama planını ortaya çıkaran üç aşamalı iş akışı. `SKILL.md` akışı yönetir; operasyonel ayrıntı bu dosyadadır.

## 1. Aşama: BAŞLANGIÇ (araştırma ve bilgi toplama)

**Amaç:** 2. aşamaya, her bölümü tahmin yürütmeden taslaklayabilecek kadar bağlamla girmek.

### Adım 1.1: Plan klasörünü kur

Her plan için standart dosya düzeni:

```
~/pazarlama-planlari/{musteri-slug}/
├── materyaller/       # Müşterinin verdiği dosyalar (sunum, denetim çıktısı, marka sesi belgesi vb.)
├── arastirma.md       # 1. aşamada (BAŞLANGIÇ) yazılır
├── ilerleme.md        # Durum makinesi; şema için Adım 1.1.1
├── bolumler/
│   ├── 01.md          # Yönetici özeti (en son yazılır, en başa konur)
│   ├── 02.md          # Stratejik çerçeve
│   ├── ...
│   └── 13.md          # Ölçüm, RACI, açık kararlar, ekler
└── nihai-plan.md      # Derlenmiş teslim dosyası (3. aşama çıktısı)
```

### Adım 1.1.1: `ilerleme.md` durum şeması

Her plan, plan kökünde tek bir `ilerleme.md` dosyası tutar. Kaldığı yerden devam etmenin tek doğru kaynağı budur. Şema:

```markdown
# {Müşteri} — Pazarlama Planı İlerlemesi

asama: baslangic | inceleme | tamamlama | tamamlandi
guncel_bolum: <numara; yalnız inceleme aşamasında anlamlı>
plan_surumu: v1
son_guncelleme: AAAA-AA-GG SS:DD

## Tamamlanan bölümler
- [ ] 2. Stratejik çerçeve
- [ ] 3. Mevcut durum
- [ ] 4. Edinme
- [ ] 5. Aktivasyon
- [ ] 6. Elde tutma
- [ ] 7. Tavsiye
- [ ] 8. Gelir
- [ ] 9. 90 günlük yol haritası
- [ ] 10. 12 aylık görünüm
- [ ] 11. Pazarlama operasyon yığını
- [ ] 12. Taktik fikir bankası
- [ ] 13. Ölçüm, RACI, açık kararlar, ekler
- [ ] 1. Yönetici özeti (en son sentezlenir)

## Onaylanan dosyalar
bolumler/02.md, bolumler/03.md, ... (yazıldıkça eklenir)

## Notlar
<arastirma.md'de olmayan açık kararlar, engeller veya ek bağlam>
```

### Adım 1.1.2: Kaldığı yerden devam etme karar ağacı

**Yol güvenliği (aşağıdaki her adımda geçerli).** `{musteri-slug}` yalnız müşteri adından üretilir: küçük harfe çevrilir, Türkçe harfler İngilizce karşılıklarına dönüştürülür (ç→c, ğ→g, ı→i, İ→i, ö→o, ş→s, ü→u; ayrıntı `pazarlama:seo-denetimi` → `references/turkce-seo.md`, harf çevirisi tablosu) ve `[a-z0-9-]` dışındaki her karakter atılır. `..`, `/` ve mutlak yollar reddedilir; `~/pazarlama-planlari/` dışında hiçbir şey okunmaz, oluşturulmaz veya silinmez.

Her çağrıda durumu şu sırayla kontrol et:

1. **`{musteri-slug}/` klasörü yok** → yeni plan. Klasörü, `materyaller/` ve boş `bolumler/` klasörünü oluştur. BAŞLANGIÇ'a geç (Adım 1.2).
2. **Klasör var, `arastirma.md` yok** → BAŞLANGIÇ yarıda kalmış. Adım 1.2'den devam et.
3. **`arastirma.md` var, `ilerleme.md` yok** → BAŞLANGIÇ bitmiş, İNCELEME başlamamış. `ilerleme.md`'yi oluştur, İNCELEME'ye 2. bölümden başla.
4. **`ilerleme.md` var, `asama: inceleme`** → İNCELEME sürüyor. `guncel_bolum`'den (veya işaretlenmemiş ilk kutudan) devam et.
5. **`ilerleme.md` var, `asama: tamamlama`** → TAMAMLAMA yarıda kalmış. 3. aşamayı yeniden çalıştır.
6. **`ilerleme.md` var, `asama: tamamlandi`** → plan bitmiş. **Sessizce üzerine yazma.** Kullanıcıya sor: *"Bu plan tamamlandı (v{N}). (a) v{N+1} olarak gözden geçirmek mi, (b) yeni bir klasörde sıfırdan plan mı, (c) belirli bir bölümü yeniden açmak mı istersin?"*

Durum her değiştiğinde `asama` ve `son_guncelleme` alanlarını güncelle.

### Adım 1.2: Mevcut materyalleri oku

`materyaller/` klasöründe dosya varsa hepsini oku. Sık gelenler:
- Yatırımcı sunumu
- Konumlandırma belgesi, marka sesi belgesi
- Müşteri araştırması, ideal müşteri profili (ICP) belgesi
- Uygulama mağazası ölçümleri, analitik ekran görüntüleri
- Yaşam döngüsü e-posta, SMS ve WhatsApp akışlarının listesi
- Önceki denetim çıktısı (ekibin yaptığı puanlı herhangi bir mevcut durum değerlendirmesi)
- SEO araştırması (anahtar kelime listesi, SEO planı)
- Pazaryeri satıcı paneli raporları (satış, iade oranı, mağaza puanı)
- Açılış toplantısının dökümü
- Kurucunun yazışma ve notları

Hepsini oku. Temel olguları okudukça `arastirma.md`'ye yaz.

**Kişisel veri:** Materyallerde müşterinin kendi müşterilerine ait kişisel veri varsa (müşteri listesi, görüşme kaydı, destek yazışması), bunları plana ve `arastirma.md`'ye kopyalama; yalnız toplu bulguyu ve anonim alıntıyı yaz. Kural ve ayrıntı: `pazarlama:pazarlama-mevzuati` (bkz. `references/kvkk.md`). Hukuki tavsiye değildir.

### Adım 1.3: Bağlı kaynaklardan canlı veri çek

Bu müşteri için araçlar bağlıysa (MCP, API veya panel erişimi) şunları çek:

- **Ahrefs veya benzeri SEO aracı** → alan adı otoritesi, organik anahtar kelimeler, geri bağlantılar, en iyi sayfalar (`pazarlama:seo-denetimi` yöntemiyle)
- **Google Analytics 4 ve Search Console** → kanala göre trafik, dönüşüm olayları, Türkçe sorgular, elde tutma eğrileri
- **Ödeme altyapısı paneli** (iyzico, PayTR, Param vb.; yurt dışı satışta Stripe veya Paddle) → aylık tekrarlayan gelir (MRR), yıllık tekrarlayan gelir (ARR), iptal, paket dağılımı, döneme göre müşteri yaşam boyu değeri (LTV)
- **App Store Connect ve Google Play Console** → mağaza ziyareti → yükleme → deneme → ödeme hunisi; dönem (kohort) bazında elde tutma
- **E-posta ve pazarlama otomasyonu aracı** → akış listesi; gönderim, açılma, tıklama, abonelikten çıkma oranları
- **E-ticaret altyapısı** (ikas, Ticimax, IdeaSoft, T-Soft, Shopify vb.) → ürün sayfası dönüşümü, ortalama sepet tutarı (AOV), tekrar satın alma oranı
- **Pazaryeri satıcı paneli** (Trendyol, Hepsiburada, n11, Amazon.com.tr vb.) → satış, iade oranı, mağaza puanı, kampanya katılımı
- **WhatsApp Business ve SMS sağlayıcısı** → konuşma ve gönderim sayıları; ticari ileti onaylarının İYS'deki durumu
- **GitHub** → depo listesi, son commit tarihleri, neyin bayatladığı
- **Notion veya iç bilgi bankası** → erişime açılmışsa iç bilgi dizini

Doğrudan çekilebilecek veriyi kullanıcıdan kopyalayıp yapıştırmasını isteme. Bağlı olmayan kaynak için panelden dışa aktarılmış dosya iste.

### Adım 1.4: Yapılandırılmış bilgi toplama

Materyallerdeki her boşluk için kullanıcıya sor. Asgari bilgi toplama on konuyu kapsar. `.agents/urun-pazarlama.md` (yoksa `.agents/product-marketing.md`) varsa önce onu oku; orada yazanı yeniden sorma.

#### Konu 1: Müşteriye genel bakış
- Şirket ne yapıyor, tek cümleyle (kurucunun kendi sözleriyle)?
- Ana ürün ne?
- Başka ürün, stok kodu (SKU) veya paket var mı?
- Ürün yayında mı, beta mı, lansman öncesi mi?
- Beta ise: kontenjan var mı? Genel kullanıma açılış ne zaman?
- Nerede satılıyor: kendi site, pazaryeri, uygulama mağazası, WhatsApp, fiziksel mağaza, bayi?

#### Konu 2: İdeal müşteri profili (ICP)
- Kimin için varsınız, tek cümleyle?
- Müşteriler ne istediklerini söylüyor?
- Gerçekte ne istiyorlar?
- Söyledikleri sorun ne? Gerçek sorunları ne?
- Demografi veya firma özellikleri (firmografi): ICP'ye tam uyan kim?

#### Konu 3: Bugünkü huni durumu
- Huninin güncel sayıları neler? (kayıt, aktivasyon, ödeme, elde tutma)
- Huninin *biçimi* ne: tıkanıklık üstte mi, ortada mı, altta mı?
- En büyük kaçak nerede?

#### Konu 4: Finansman durumu
- Şirket nasıl finanse ediliyor: kendi kaynağı (bootstrap), kredi, hibe veya destek programı, melek yatırımcı, pre-seed, tohum (seed), A serisi vb.?
- Bugüne kadar toplam ne kadar yatırım alındı (varsa)?
- Aylık nakit yakma (burn) ve kalan süre (runway)?
- Süren bir yatırım turu var mı? Ne zaman kapanacak?
- Öne çıkan yatırımcılar?
- Yatırımcı sunumlarında dış pazarlama yöneticisiyle çalışıldığından söz edilebilir mi?

#### Konu 5: Ekip
- Kurucular ve her birinin sahiplendiği alanlar (ürün, pazarlama, satış vb.)?
- Ekipteki diğer roller ve pazarlamaya dokunan işleri?
- Pazarlamaya dokunan danışmanlar?
- Ajanslar, serbest çalışanlar, yarı zamanlı yöneticiler?
- Göze batan boşluklar nerede?
- Ekibin bugünkü pazarlama sorumlusu (varsa) hangi biçimde: π-biçimli (iki derin uzmanlık), T-biçimli (bir derin, geniş genel bilgi) veya yalnız uygulayıcı? 11. bölümdeki RACI ve 9. bölümdeki ilk işe alım önerisi bu çerçeveye dayanır ([ekip-ve-ajans-modeli.md](ekip-ve-ajans-modeli.md)).

#### Konu 6: Bütçe
- Bugünkü aylık pazarlama harcaması, kalem kalem: ücretli edinme (reklam), araçlar, ajans ve danışman ücretleri, personel? Tutarlar KDV dâhil mi hariç mi?
- Bu harcama hangi bütçe kademesine denk geliyor ([finansman-asamalari.md](finansman-asamalari.md))?
- Bir sonraki yatırım turu, kredi veya yoğun sezon gelirleriyle hangi bütçe açılıyor?
- Biliniyorsa harmanlanmış müşteri edinme maliyeti (CAC): maaşlar, içerik maliyeti, araçlar, ajans ücretleri dâhil, yalnız reklam harcaması değil. Bilinmiyorsa 13. bölümde en önemli açık karar olarak işaretle; her gelir tahmini buna bağlıdır.
- Müşteri başına ortalama aylık gelir (ARPC) ve yıllık elde tutma oranı (veya iptal oranı); böylece `butce-planlama.md`'deki hesap 8. bölüme (Gelir) ve 10. bölüme (12 aylık görünüm) uygulanabilir.

#### Konu 7: Aktif kanallar
- Edinme: organik SEO, ücretli arama, ücretli sosyal medya, pazaryeri reklamları, içerik, sosyal medya, WhatsApp, ortaklıklar, etkinlik ve fuarlar, basın ve halkla ilişkiler, elçiler vb.; her biri için durum (yayında / durduruldu / hiç denenmedi)
- Aktivasyon: ilk kullanım (onboarding) durumu, kayıt akışı, ödeme duvarı (paywall), ilk oturum deneyimi, uygulama mağazası sayfası, ödeme adımı (taksit, kapıda ödeme, havale/EFT)
- Elde tutma: yaşam döngüsü e-posta, SMS ve WhatsApp akışlarının durumu, uygulama içi yükseltmeler, iptal eden dönem
- Tavsiye: program var mı, nasıl atfediliyor, kendiliğinden gelen ilgi
- Gelir: fiyat yapısı, paket dağılımı, son denemeler

#### Konu 8: Daha önce yapılanlar
Bu planın hangi geçmiş işleri anması gerekiyor?
- Büyük lansmanlar ve tarihleri
- Basında yer alma ve kimin yazdığı
- İçerik sütunları, merkez içerikler
- Ortaklıklar
- Ödüller ve sertifikalar
- Tanınmış müşteriler veya kullanıcılar (adı izinle anılabilenler)
- Daha önce çalışılan danışmanlar ve yarı zamanlı yöneticiler

#### Konu 9: Süren ve takılan işler
- Taslağı hazır ama yayımlanmamış ne var? Neden?
- Aylardır "neredeyse hazır" olan ne?
- Her birini ne engelliyor?
- Bozuk veya açıkça zarar veren ne var?

#### Konu 10: Stratejik duruş
- Bu çeyrek düzeltilmesi gereken en önemli şey (kurucunun görüşü)
- Bu çeyrek görmezden gelinmesi gereken en önemli şey (kurucunun görüşü)
- Yatırımcıların veya yönetim kurulunun en çok sorduğu konu
- Başka yerde görünmeyen kısıtlar (hukuki, ortaklıkla ilgili, markayla ilgili)
- **Yasal hazırlık durumu:** İYS kaydı, ticari ileti onayının nasıl toplandığı, KVKK aydınlatma metni, çerez onayı, mesafeli satış sözleşmesi ve ön bilgilendirme, abonelik iptal yolu. Kaynak: `.agents/urun-pazarlama.md` → "Yasal hazırlık" bölümü (`pazarlama:urun-pazarlama`). "Yok" veya "bilinmiyor" olan her madde, 9. bölümün ilk iki haftasına iş ve 13. bölüme açık karar olarak girer.
- **Düzenlenmiş sektör mü?** Ürün bahis ve şans oyunları, kripto varlık, sağlık, ilaç veya takviye gıda, alkol, tütün, finans, sigorta, avukatlık veya emlak alanındaysa kanal seçimi baştan kısıtlıdır. Kesin hüküm verme; `pazarlama:pazarlama-mevzuati` (bkz. `references/sektorel-kisitlar.md`). Hukuki tavsiye değildir.

### Adım 1.5: Mevcut durumu puanla

`references/mevcut-durum-puanlamasi.md`'deki 17 başlıklı puanlama tablosunu ölçüt olarak kullan. İki yol var:

- **Zengin materyalden.** Ekip sunum, önceki içerik denetimi, marka sesi belgesi, yakın tarihli konumlandırma çalışması veya açılış toplantısı dökümü paylaştıysa bunlardan puanla. Bölüm başlığına "materyalden puanlandı" yaz.
- **Ayrı yapılmış bir denetimden.** Ekibin elinde puanlanmış bir mevcut durum değerlendirmesi varsa (biçimi ne olursa olsun) o puanları doğrudan al. İşi yeniden yapma.

İki yolda da çıktı, planın 3. bölümüne giren 17 satırlık puan tablosu ve güçlü ve zayıf yanların nerede toplandığını söyleyen 2-4 cümlelik "biçim yorumu"dur.

### Adım 1.6: `arastirma.md`'yi yaz

Hepsini şu yapıyla `arastirma.md`'de topla:

```markdown
# {Müşteri} — Pazarlama Planı Araştırma Kaydı

**Tarih:** AAAA-AA-GG
**Hazırlayan:** (planı hazırlayanın rolü)

## Şirketin özeti
- Tek cümlelik tanım
- Aşama (kendi kaynağı / pre-seed / tohum / A serisi vb.)
- Ürün durumu (beta / genel kullanımda)
- Satış kanalları (site, pazaryeri, uygulama mağazası, WhatsApp, mağaza)

## ICP
- Birincil ICP
- Söylenen ve gerçek sorun
- Demografi / firmografi

## Bugünkü huni durumu
- Güncel sayılar
- Huninin biçimi
- En büyük kaçak

## Finansman
- Toplam yatırım veya finansman kaynağı
- Süren tur veya kredi durumu
- Kalan süre (runway)

## Ekip
- Kurucular ve sahiplendikleri alanlar
- Kişi bazında pazarlama yüzeyi
- Boşluklar

## Bugünkü pazarlama bütçesi
- Aylık toplam (TL, tarih notu ve KDV dâhil/hariç bilgisiyle)
- Kalem dağılımı
- Kademe eşleşmesi

## Aktif kanallar
[Edinme, aktivasyon, elde tutma, tavsiye, gelir aşamalarına göre]

## Daha önce yapılanlar (planda anılacak)
[Liste]

## Süren ve takılan işler
[Engelleriyle liste]

## Stratejik duruş
- Kurucunun bir numaralı önceliği
- Kurucunun bir numaralı "şimdilik değil"i
- Yatırımcı baskı noktaları
- Kısıtlar

## Yasal hazırlık durumu
[İYS, ticari ileti onayı, KVKK aydınlatma, çerez onayı, mesafeli satış, abonelik iptal yolu: var / yok / bilinmiyor. Hukuki değerlendirme değil, durum kaydı.]

## Mevcut durum puanları
[`references/mevcut-durum-puanlamasi.md` ile 17 başlığın puanı. Önceden puanlanmış bir denetim varsa o puanları yapıştır. Yoksa "materyalden puanlandı" yaz.]

## Okunan materyaller
[materyaller/ içindeki dosyalar ve okunma zamanı]
```

Kaydet. 2. aşamaya geç.

---

## 2. Aşama: İNCELEME (bölüm bölüm taslak)

**Amaç:** Plan şablonunun (`references/plan-sablonu.md`) 13 bölümünün hepsini sırayla taslaklamak, kullanıcı onayı almak ve ilerledikçe kaydetmek.

### Adım 2.1: `ilerleme.md`'yi başlat

Adım 1.1.1'deki şemayı kullan. `asama: inceleme`, `guncel_bolum: 2`, `plan_surumu: v1` yap ve `son_guncelleme`'yi işle.

### Adım 2.2: Bölümleri şu sırayla geç: 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, sonra 1

1. bölüm (Yönetici özeti) diğer bütün bölümlerin sonuçlarına dayandığı için **en son** taslaklanır. 2'den 13'e sırayla ilerle, sonra 1. bölümü diğerlerinden sentezle. Derlenmiş `nihai-plan.md` her zaman 1 → 13 sırasıyla sunulur.

Her bölüm için `references/plan-sablonu.md`'deki şablonla taslak hazırla. Sonra sohbette:

1. Taslağı sun (kısa bölümleri tam metin, uzun bölümleri önce madde madde ana hatlarıyla)
2. Sor: *"Onaylıyor musun, değiştirelim mi, derinleştirelim mi?"*
3. Kullanıcı onaylayana kadar düzelt
4. Onaylanan metni `bolumler/01.md` ... `bolumler/13.md` dosyalarına kaydet (bölüm başına bir dosya, sıralama için başında sıfırla). Kalıcı kayıt budur; kaldığı yerden devam etme buna bağlıdır.
5. `ilerleme.md`'deki kutuyu işaretle
6. Sonraki bölüme geç

### Adım 2.3: Bölümlere özel notlar

**1. bölüm (Yönetici özeti)** 2-13. bölümler onaylandıktan sonra onlardan sentezlenir. En son yaz, belgede en başa koy.

**3. bölüm (Mevcut durum)** `references/mevcut-durum-puanlamasi.md`'deki 17 başlıklı puanlamayı kullanır. Önceden puanlanmış bir denetim varsa o puanları yapıştır; yoksa eldeki materyalden puanla. Yasal hazırlık durumu da bu bölümde yer alır.

**4-8. bölümler (AARRR)** aynı iç yapıyı izler: mevcut durum, plan (numaralı hamleler), 90 günlük hamleler, 12 aylık görünüm, skill'ler ve araçlar. "Skill'ler ve araçlar" alt bölümünü atlama; planı operasyonel olarak dürüst yapan odur.

**11. bölüm (Pazarlama operasyon yığını)** 4-8. bölümlerde adı geçen hamlelerden ve skill-aşama eşlemesinden (`SKILL.md` → "Plan bileşenlerinin skill eşlemesi" ve operasyon yığını eşlemesi: [operasyon-yigini.md](operasyon-yigini.md)) üretilebilir.

**12. bölüm (Fikir bankası)** `pazarlama:pazarlama-fikirleri`'ndeki 139 fikrin AARRR eşlemesinden (fikir çapraz tablosu: [fikir-capraz-tablosu.md](fikir-capraz-tablosu.md)) ve müşteriye özgü filtrelerden üretilir: marka sesiyle çatışan fikirler elenir, finansman zamanlamasına göre durumlar kayar, fikrin Türkiye durumu ("uygun değil/düzenlenmiş") dikkate alınır.

**13. bölüm** en sondadır. Açık kararlar etki büyüklüğüne göre sıralanır. Ekler yalnız ekibin erişebildiği dosyalara bağlantı verir (bilgisayara özel yollar konusunda uyar).

### Adım 2.4: Marka sesi tutarlılığı

Müşterinin belgelenmiş marka sesi kuralları varsa (`arastirma.md`'de ve 2. bölümde kayıtlı), her bölüm bunlara uyar. Sık görülen ses kısıtları:
- Kelime kuralları (EVET / HAYIR listeleri)
- Hitap: sen mi siz mi (`.agents/urun-pazarlama.md` → Marka sesi → Hitap)
- Harekete geçirici mesaj (CTA) kuralları (ör. "asla baskı yok")
- İçeri davet eden mi, açıklayan mı anlatım
- Ton (ör. "otoriter ama erişilebilir", "samimi ama profesyonel")

Bir bölümün taslağı marka sesini ihlal ediyorsa kullanıcıya göstermeden önce yeniden yaz. Türkçe metinde yapay zekâ kokan kalıpları `pazarlama:metin-yazarligi` → `references/yapay-zeka-kokusu.md` listesine göre ayıkla.

---

## 3. Aşama: TAMAMLAMA (derleme, doğrulama, paylaşma)

**Amaç:** `nihai-plan.md`'yi üretmek ve istenirse ortak bir depoda yayımlamak.

### Adım 3.1: Derle

Başlamadan önce `ilerleme.md`'de `asama: tamamlama` yap. `bolumler/01.md` ... `bolumler/13.md` dosyalarını (taslak sırası ne olursa olsun 1 → 13 sırasıyla) `nihai-plan.md`'de birleştir. Ekle:
- Tarih ve "v1" sürüm işaretli başlık
- "Hazırlayan / Kimin için / Tarih / Durum" bilgi bloğu
- Notion'a yapıştırınca çalışan bölüm bağlantıları

### Adım 3.2: Doğrulama turu

Yazdırmadan önce:

- **Çapraz başvuru kontrolü:** Her fikir numarası ("fikir #17" gibi) `pazarlama:pazarlama-fikirleri` → `references/fikirler-kategoriye-gore.md`'deki fikirle eşleşiyor. Anılan her skill `pazarlama:<ad>` biçiminde ve bu pakette gerçekten var; paket dışı bir araç veya skill ise "dış bağımlılık" diye işaretli.
- **Araç kontrolü:** 11. bölümde anılan her araç, müşterinin elinde gerçekten var (`arastirma.md`'ye göre) veya "ileride / henüz bağlı değil" diye işaretli.
- **Yol kontrolü:** Çıktıda bilgisayara özel yol yok (Windows kullanıcı klasörü, macOS veya Linux ev dizini altındaki mutlak yollar). Bunları açıklayıcı ifadelerle değiştir.
- **Ses kontrolü:** Marka sesi kurallarına göre son okuma. İhlalleri işaretle ve düzelt.
- **Mevzuat kontrolü:** Planda madde numarası, süre, oran veya ceza tutarı yazılı değil; her mevzuat noktası kısa özet + `pazarlama:pazarlama-mevzuati` ilgili referans dosyası + "hukuki tavsiye değildir" biçiminde.
- **TL kontrolü:** Her mutlak TL tutarının yanında tarih notu ("Aralık 2026 itibarıyla" gibi) ve KDV dâhil/hariç bilgisi var; bütçe mümkün olduğunca gelire oranla da ifade edilmiş.
- **Açık karar kontrolü:** Bilgi toplamadan kalan her "belirsiz" veya cevapsız soru, gövdeye gizlenmemiş, 13. bölümün açık kararlarında listelenmiş.
- **Anma kontrolü:** `arastirma.md`'deki "daha önce yapılanlar" listesinin her maddesi planda bir yerde anılmış.

### Adım 3.3: Yazdır

`nihai-plan.md`'yi plan klasörüne yaz. Sohbete bir özet yaz:

> *"Pazarlama Planı v1, `~/pazarlama-planlari/{musteri-slug}/nihai-plan.md` dosyasına kaydedildi. 13 bölüm, yaklaşık X.XXX kelime. Notion'a yapıştırmaya veya ekiple paylaşmaya hazır."*

### Adım 3.4: Yayımla (isteğe bağlı)

Müşteri planları gizli bütçe, ölçüm ve finansman bilgisi içerir. Plan yalnız **gizli (private) olduğu doğrulanmış bir depoya** ve yalnız müşterinin bu planı o deponun üyeleriyle paylaşmaya **açıkça izin vermesiyle** yayımlanır.

Kullanıcıya sor:
> *"Ekip erişebilsin diye bunu gizli bir GitHub deposuna yayımlamamı ister misin? İstersen hedef depo ve yol ne (ör. `{musteri-org}/{musteri-baglam}/pazarlama/plan.md`) ve müşteri bu planın o deponun üyeleriyle paylaşılmasına açıkça izin verdi mi?"*

Klonlamadan, kopyalamadan, commit etmeden veya push etmeden önce:
- Bu plan ve bu depo kitlesi için müşterinin açık iznini teyit et. Genel bir "evet, yayımla" yetmez.
- Deponun gizli olduğunu salt okunur depo bilgisinden doğrula; depo veya kuruluş adından çıkarım yapma.
- Depo herkese açıksa, gizliliği doğrulanamıyorsa veya müşteri izni eksikse `nihai-plan.md`'yi yerelde bırak, engeli açıkla ve gizli bir hedef ya da eksik teyidi iste. Bu koşullardan biri karşılanmadıkça klonlama, kopyalama, commit veya push yapma.
- Planda kişisel veri olmadığını kontrol et (müşteri adları, iletişim bilgileri, görüşme alıntılarında kimliği belli eden ayrıntı). Barındırma hizmetinin sunucuları yurt dışındaysa kişisel veri aktarımı ayrıca KVKK konusudur: `pazarlama:pazarlama-mevzuati` (bkz. `references/kvkk.md`). Hukuki tavsiye değildir.

Yalnız bütün koşullar karşılanınca:
- Hedef depoyu klonla (veya klonlanmış kabul et)
- Kullanıcının tercihine göre bir özellik branch'i aç veya doğrudan main'e push et
- `nihai-plan.md`'yi hedef yola kopyala
- Eklerdeki yolları depoya göreli yollara çevir (bilgisayar yolları değil)
- Commit + push
- Commit adresiyle teyit et

Hayırsa yerelde bırak. Bitti.

### Adım 3.5: Tamamlandı olarak işaretle

`ilerleme.md`'de `asama: tamamlandi` yap ve `son_guncelleme`'yi işle. Bu son durumdur ve sonraki çağrıların planın üzerine sessizce yazmasını önler (bkz. Adım 1.1.2, 6. durum).

---

## Bir plana kaldığı yerden devam etmek

Devam etme tamamen Adım 1.1.2'deki karar ağacına bağlıdır; her çağrıda durumu o sırayla kontrol et.

Kullanıcı *"baştan başlayalım"* derse → var olan klasörü silmek mi yoksa önce `arsiv/` klasörüne taşımak mı istediğini sor; sessizce üzerine yazma.
Kullanıcı *"X. bölümü yeniden yap"* derse → `ilerleme.md`'de o kutunun işaretini kaldır, `bolumler/0X.md`'yi sil ve yeniden taslakla.

## Dikkat edilecek hatalar

- **Bilgi toplamayı atlamak.** Düzgün bilgi toplamadan yazılan plan geneldir ve kurucuyla ilk temasta dağılır. Kullanıcı açıkça vazgeçmedikçe on konunun tamamını sor.
- **Var olmayan veriyi varmış gibi göstermek.** Bir sayıyı (güncel MRR, elde tutma oranı vb.) teyit edemiyorsan tahmin etme. Plana `[BELİRSİZ: ekiple teyit edilecek]` yaz ve açık kararlara ekle.
- **Marka sesini yok saymak.** Müşterinin güçlü bir sesi varsa (çoğunun vardır) her bölüm ona uyar. Metne yakın bir şey taslaklamadan önce ses kurallarını oku.
- **Fikir bankasını şişirmek.** 12. bölüm ancak gerekçeli atlama listesini içeriyorsa kapsamlıdır. 139'a ulaşmak için uymayan fikirleri doldurma.
- **Rahatsız edici ölçümleri geçiştirmek.** İptal yüksek veya aktivasyon düşükse Mevcut durum bölümünde adını koy. Kurucular şekerle kaplanmış ifadenin ardındakini okur.
- **Finansman mantığını unutmak.** Müşteri yatırım turunun ortasındaysa plan, tur kapandığında neyin değiştiğini anlatmalı. Bunu atlamak planı bir dilek listesine çevirir.
- **Yasal hazırlığı sona bırakmak.** İYS kaydı veya KVKK aydınlatma metni yokken SMS, e-posta veya yeniden hedefleme kampanyası planlamak, ilk haftada durması gereken bir işi çeyreğin ortasına taşır. Eksikleri 9. bölümün ilk iki haftasına koy.
