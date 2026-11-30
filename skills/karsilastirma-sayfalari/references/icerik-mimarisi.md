# Karşılaştırma Sayfaları İçin İçerik Mimarisi

Ölçeklenebilir karşılaştırma sayfaları için rakip verisinin nasıl yapılandırılacağı ve güncel tutulacağı.

## İçindekiler
- Merkezî rakip verisi
- Rakip veri şablonu
- Kendi ürün verin
- Sayfa üretimi
- Dizin sayfası yapısı (alternatifler dizini, karşılaştırmalar dizini, dizin sayfası iyi uygulamaları)
- Alt bilgi (footer) gezinmesi

## Merkezî rakip verisi

Her rakip için tek bir doğru kaynak oluştur:

```
rakip-verisi/
├── ornek-ajanda.yaml
├── ornek-randevu.yaml
├── ornek-takvim.yaml
└── ...
```

Dosya adları küçük harfli, tireli ve Türkçe karaktersizdir; kurallar `pazarlama:seo-denetimi` → `references/turkce-seo.md` ile aynı.

**`rakip-profilleri/` ile ilişkisi:** `pazarlama:rakip-profili` her rakip için ham veriyi ve tam profili `rakip-profilleri/` altında tutar. `rakip-verisi/` ise o profilden alınmış, sayfada yayımlanmaya uygun alt kümedir. Bir olgu değiştiğinde önce profili güncelle (değişiklik günlüğüyle), sonra sayfa verisini. Profilde "çıkarım" diye işaretlenmiş bir şeyi sayfa verisine olgu olarak taşıma.

---

## Rakip veri şablonu

Rakip başına şunları belgele. Aşağıdaki örnek kurgusal bir randevu uygulamasıdır; köşeli parantezli değerler gerçek veriyle doldurulur.

```yaml
ad: Ornek Ajanda            # kurgusal
site: ornekajanda.example
slogan: "[sitedeki slogan, birebir]"
kurulus: "[yıl; kaynak: ticaret sicili ilanı veya hakkımızda sayfası]"
merkez: "[il]"

# Konumlandırma
birincil_kullanim: "kuaför ve güzellik salonları için randevu"
hedef_kitle: "tek şubeli küçük işletmeler"
pazardaki_yeri: "uygun fiyatlı, basit"

# Kaynak (yeniden yayımlamadan önce tekrar doğrula)
son_dogrulama: 2026-11-30
kaynaklar:
  fiyat: ornekajanda.example/fiyatlar
  ozellikler: ornekajanda.example/yardim + deneme hesabı
  yorumlar: "Şikayetvar marka sayfası ve Google Play Türkiye, 2026-09-01 / 2026-11-30"
profil: rakip-profilleri/ornek-ajanda.md

# Fiyat
fiyat_modeli: şube başına aylık abonelik
ucretsiz_plan: true
ucretsiz_plan_sinirlari: "[sitede yazdığı gibi]"
paketler:
  - ad: Başlangıç
    tutar: "[tutar] TL / şube / ay"
    kdv: dahil            # dahil | haric | belirtilmemis
    gorulen_yer: site     # site | uygulama içi | pazaryeri | satış görüşmesi
    tarih: 2026-11-30
  - ad: Kurumsal
    tutar: teklifle
odeme: "[kart, havale/EFT, taksit; görüldüyse]"
doviz_fiyatli: false

# Özellikler (1-5 veya tarif; iç kullanım içindir, sayfada puan olarak yayımlama)
ozellikler:
  online_randevu: 5
  sms_hatirlatma: 4
  whatsapp_hatirlatma: "görülmedi (yardım belgeleri, 2026-11-30)"
  cok_subeli_yonetim: 2
  on_muhasebe_entegrasyonu: "[ad], yardım belgesine göre"
  mobil_uygulama: 3

# Güçlü yanlar (dürüst ol; her birinin kaynağı)
guclu_yanlar:
  - "Kurulumu hızlı (deneme hesabı, 2026-11-30)"
  - "Ücretsiz planı tek çalışanlı işletmeye yetiyor (fiyat sayfası)"

# Zayıf yanlar (adil ol; her birinin kaynağı)
zayif_yanlar:
  - "Çok şubeli raporlama sınırlı (yardım belgesi, 2026-11-30)"

# Kimin için uygun
kimler_icin_uygun:
  - Tek şubeli küçük salonlar
  - Randevuyu ilk kez dijitale taşıyanlar

# Kimin için uygun değil
kimler_icin_uygun_degil:
  - Çok şubeli zincirler
  - Ön muhasebeyi aynı yerden yürütmek isteyenler

# Sık şikâyetler (yorumlardan; tema düzeyinde, kaynak ve tarih aralığıyla, ad yok)
sik_sikayetler:
  - tema: "Hatırlatma mesajlarının gecikmesi"
    kaynak: "Şikayetvar, 2026-09-01 / 2026-11-30"

# Geçiş notları
gecis:
  zorluk: orta
  veri_disa_aktarma: "CSV (müşteri listesi), görüldüğü yer: yardım belgesi"
  tasinanlar: "müşteri listesi, hizmet listesi"
  tasinmayanlar: "geçmiş randevular, SMS şablonları"
  tahmini_sure: "küçük salon için 1-2 gün (kendi geçiş deneyimimiz)"

# Yayın notu
rakip_adi_hukukcu_onayi: "[evet / hayır; tarih]"
```

Kurallar:

- Her olgu alanının yanında veya `kaynaklar` altında kaynağı ve tarihi bulunur. Kaynağı olmayan alan sayfaya girmez.
- "Görülmedi" ile "yok" ayrı yazılır (bkz. `SKILL.md`, kanıt disiplini).
- Rakibi kurgusal ada çevirmen gerekmez; bu örnek yalnız şablonu göstermek için kurgusaldır.
- Yorum yazanların, rakibin çalışanlarının veya müşterilerinin adını dosyaya koyma.

---

## Kendi ürün verin

Aynı yapıyı kendin için de kur; dürüst ol:

```yaml
ad: "[Ürünün]"
# ... aynı alanlar

guclu_yanlar:
  - "[Gerçek güçlü yanların; belgesiyle]"

zayif_yanlar:
  - "[Dürüst zayıflıkların]"

kimler_icin_uygun:
  - "[İdeal müşterilerin]"

kimler_icin_uygun_degil:
  - "[Başka bir şey kullanması gerekenler]"
```

Kendi ölçülebilir üstünlük iddiaların ("2 kat daha hızlı", "en uygun fiyatlı") için belgeyi bu dosyada an: belge adı, kuruluş, tarih.

---

## Sayfa üretimi

Her sayfa merkezî veriden beslenir:

- **Rakip adı geçmeyen sayfa:** Kendi verin + rakip verilerinden türetilmiş, marka içermeyen seçenek türleri
- **X alternatifi sayfası:** Rakip verisi + kendi verin
- **X alternatifleri sayfası:** Rakip verisi + kendi verin + diğer alternatifler
- **Biz vs X sayfası:** Kendi verin + rakip verisi
- **X vs Y sayfası:** İki rakibin verisi + kendi verin

**Faydaları:**
- Rakip fiyatını bir kez güncellersin, her yerde güncellenir
- Yeni bir özellik karşılaştırmasını bir kez eklersin, bütün sayfalarda görünür
- Sayfalar arasında tutarlı doğruluk
- Ölçekte bakımı kolay

Sayfa her üretildiğinde `son_dogrulama` tarihini sayfanın kaynak ve tarih notuna taşı. Bu tarih belirlediğin güncelleme aralığından eskiyse sayfayı yayımlamadan önce veriyi yeniden doğrula.

---

## Dizin sayfası yapısı

### Alternatifler dizini

**URL:** `/alternatifler`

**Amaç:** Bütün "X alternatifi" sayfalarını listelemek

**Sayfa yapısı:**
1. Başlık: "Alternatif olarak [Ürünün]"
2. İnsanların sana neden geçtiğine kısa giriş
3. Bütün alternatif sayfalarının listesi:
   - Rakip adı (logo değil)
   - O rakibe göre temel farkı anlatan tek cümle
   - Tam karşılaştırmaya bağlantı
4. Geçişin yaygın nedenleri (toplu)
5. Eylem çağrısı

**Örnek:**
```markdown
## Alternatif olarak [Ürünün]

Geçmeyi mi düşünüyorsun? [Ürünün]'ün değerlendirdiğin araçlarla nasıl karşılaştırıldığına bak:

- **[Rakip A alternatifi](/alternatifler/rakip-a-alternatifi)**: [X]'e ihtiyacı olan ekipler için
- **[Rakip B alternatifi](/alternatifler/rakip-b-alternatifi)**: [Y]'ye ihtiyacı olan ekipler için
- **[Rakip C alternatifi](/alternatifler/rakip-c-alternatifi)**: [Z]'ye ihtiyacı olan ekipler için
```

Rakip adı geçen dizin sayfası da rakip adı geçen sayfalarla aynı kurala girer: Türkiye'deki kitleye yönelik sitede kurulmaz, yalnız yurt dışı pazarlar içindir (`SKILL.md`, "Türkiye'de rakip adı: önce bunu oku").

---

### Karşılaştırmalar dizini

**URL:** `/karsilastirma` veya `/vs`

**Amaç:** Bütün "Biz vs X" ve "X vs Y" sayfalarını listelemek

**Sayfa yapısı:**
1. Başlık: "[Ürünün]'ü karşılaştır"
2. Bölüm: "[Ürünün] ve rakipleri": doğrudan karşılaştırmaların listesi
3. Bölüm: "İkili karşılaştırmalar": X vs Y sayfalarının listesi
4. Kısa yöntem notu (karşılaştırmaların nasıl hazırlandığı, hangi kaynaklara dayandığı, ne sıklıkla güncellendiği)
5. Eylem çağrısı

Rakip adı geçmeyen rehberler (Biçim 0) için ayrı bir dizin kurulabilir: `/rehber` veya `/secim-rehberi`.

---

### Dizin sayfası iyi uygulamaları

**Güncel tut:** Yeni bir karşılaştırma sayfası eklediğinde ilgili dizine de ekle.

**İç bağlantılar:**
- Dizinden her sayfaya bağlantı
- Her sayfadan dizine geri bağlantı
- İlgili karşılaştırmalar arasında çapraz bağlantı

**SEO değeri:**
- Dizin sayfaları "[kategori] programları karşılaştırma" gibi geniş aramalarda sıralama alabilir
- Bağlantı değerini tek tek karşılaştırma sayfalarına aktarır
- Arama motorlarının bütün karşılaştırma içeriğini bulmasına yardım eder

**Sıralama seçenekleri:**
- Popülerliğe göre (Türkiye'deki arama hacmi)
- Alfabetik
- Kategori veya kullanım durumuna göre
- Eklenme tarihine göre (güncelliği gösterir)

Dizindeki sıralama bir "en iyi" sıralaması gibi okunacaksa hangi ölçüte göre sıralandığını sayfada yaz.

**Dizin sayfasına ekle:**
- Güvenilirlik için son güncelleme tarihi
- Kaç karşılaştırma bulunduğu
- Çok sayfa varsa hızlı filtreler

---

## Alt bilgi (footer) gezinmesi

Alt bilgi bütün pazarlama sayfalarında görünür; bu yüzden karşılaştırma sayfaları için güçlü bir iç bağlantı fırsatıdır.

### Seçenek 1: Dizin sayfalarına bağlantı (en az)

En azından karşılaştırma dizinlerine alt bilgiden bağlantı ver:

```
Alt bilgi
├── Karşılaştır
│   ├── Alternatifler →  /alternatifler
│   ├── Karşılaştırmalar →  /karsilastirma
│   └── Seçim rehberleri →  /rehber
```

Böylece her pazarlama sayfası karşılaştırma içeriği merkezine bağlantı değeri aktarır.

### Seçenek 2: Biçime göre alt bilgi sütunları (SEO için önerilen)

Daha güçlü iç bağlantı için kurduğun her biçime ayrı bir sütun aç ve en önemli rakiplerine doğrudan bağlantı ver:

```
Alt bilgi
├── [Ürün] vs                  ├── Alternatifler              ├── Karşılaştır
│   ├── vs Rakip A             │   ├── Rakip A alternatifi    │   ├── Rakip A vs Rakip B
│   ├── vs Rakip B             │   ├── Rakip B alternatifi    │   ├── Rakip C vs Rakip D
│   ├── vs Rakip C             │   ├── Rakip C alternatifi    │   ├── Rakip A vs Rakip C
│   ├── ...                    │   ├── ...                    │   ├── ...
│   └── Tümünü gör →           │   └── Tümünü gör →           │   └── Tümünü gör →
```

**Kurallar:**
- Sütun başına en fazla 8 bağlantı (Türkiye'deki arama hacmine göre en önemli rakipler)
- Tam dizine "Tümünü gör" bağlantısı ekle
- Yalnız gerçekten sayfasını kurduğun biçimler için sütun aç
- Arama hacmi en yüksek rakiplere öncelik ver

**Türkiye notu:** Alt bilgi her sayfada göründüğü için rakip adları sitenin tamamına yayılır. Türkiye'deki kitleye yönelik sitede alt bilgiye rakip adı koyma; Seçenek 1'i ve rakip adı geçmeyen rehberleri kullan. Rakip adlı sütunlar yalnız yurt dışı pazarlara yönelik sitede düşünülebilir.

### Alt bilgi bağlantıları neden önemli

1. **Site geneline dağılım:** Alt bilgi bağlantıları her pazarlama sayfasında görünür ve sitenin bütününden karşılaştırma içeriğine bağlantı değeri aktarır
2. **Tarama verimliliği:** Arama motorları bütün karşılaştırma sayfalarını hızla bulur
3. **Kullanıcı keşfi:** Ürünü değerlendiren ziyaretçiler karşılaştırmaları kolayca bulur
4. **Rekabetteki yer:** Arama motorlarına bu alanda önemli bir oyuncu olduğunu gösterir

### Uygulama notları

- Yeni ve öncelikli bir karşılaştırma sayfası eklediğinde alt bilgiyi güncelle
- Alt bilgiyi sade tut; her karşılaştırmayı değil, en önemlilerini listele
- Sütun başlıklarını URL yapınla eşle (ör. "vs" sütunu → `/vs/` adresleri)
- Mobili düşün: sütunlar alt alta dizilebilir, önceliğe göre sırala
- Menü ve alt bilgi kalıpları: `pazarlama:site-mimarisi` → `references/menu-kaliplari.md`
