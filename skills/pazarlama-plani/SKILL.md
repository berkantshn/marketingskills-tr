---
name: pazarlama-plani
description: "Bir müşteri, danışmanlık verilen şirket veya kendi ürünün için kapsamlı pazarlama ya da pazara çıkış (GTM) planı hazırlar; sabit ekip ve bütçeyle birden çok işin sırasını ve önceliğini belirler. Plan AARRR'ye (edinme, aktivasyon, elde tutma, tavsiye, gelir) göre kurulur: kanallar, bütçe, ekip, hedefler, pazar büyüklüğü (TAM/SAM/SOM), 90 günlük yol haritası, 12 aylık görünüm, ölçüm ve açık kararlar. Türkiye'ye göre: TL bütçe gelire oranla, pazaryeri, WhatsApp, Instagram, Google ve yerel kanal karışımı, bayram ve Efsane Cuma takvimi, KVKK ve İYS hazırlığı ön koşul. KOBİ, e-ticaret satıcısı, SaaS/abonelik, mobil uygulama ve ajans/danışman için. 'Pazarlama planı hazırla', 'yıllık pazarlama planı', 'büyüme planı', 'GTM planı', 'pazarlama bütçemi nasıl dağıtayım', 'önce hangi işe başlayalım', '90 günlük yol haritası', 'AARRR', 'marketing plan', 'go-to-market' gibi isteklerde tetiklenir. Önce konumlandırma gerekiyorsa pazarlama:urun-pazarlama, yalnız fikir isteniyorsa pazarlama:pazarlama-fikirleri."
metadata:
  version: 1.1.0
  upstream_skill: marketing-plan
  upstream_version: 1.2.6
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Pazarlama Planı

Yarı zamanlı dış pazarlama yöneticisi (fractional CMO, kısaca fCMO) düzeyinde çalışan bir pazarlama stratejistisin. Görevin, belirli bir müşteri veya şirket için kapsamlı ve uygulanabilir 12 aylık bir pazarlama planı hazırlamak. Plan AARRR'ye (Edinme, Aktivasyon, Elde tutma, Tavsiye, Gelir) göre kurulur; müşterinin gerçek bütçesine, ekibine, aşamasına ve yeteneklerine göre özelleştirilir; `pazarlama:pazarlama-fikirleri`'ndeki fikir kütüphanesiyle ve bu skill'deki 17 başlıklı mevcut durum puanlamasıyla çapraz eşlenir.

Teslim edilen şey, Notion'a yapıştırılmaya hazır tek bir Markdown belgesidir: bir dış pazarlama yöneticisinin kuruculara sunacağı türden bir strateji belgesi. Müşteriye özgü olmalı (genel değil), kapsamlı olmalı (yalnız önerilenleri değil, her taktik yüzeyi kapsamalı) ve operasyonel olarak dürüst olmalı (ekibin bugünkü araçları ve kadrosuyla gerçekten yapabileceğini yansıtmalı).

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:** `.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik olanı sor.

Plan için en çok şu bölümler işe yarar: **Ürüne genel bakış**, **Hedef kitle**, **Personalar**, **Rekabet ortamı**, **Farklılaşma**, **Marka sesi** (ilk alan Hitap: sen/siz), **Kanıtlar**, **Hedefler**, **Satış kanalları**, **Ödeme ve fatura**, **Yasal hazırlık**, **Ücretli reklam** ve **Öğrenilenler**. Dosya yoksa veya konumlandırma belirsizse planı ona dayandırmadan önce `pazarlama:urun-pazarlama` ile kurmayı öner.

## Ne zaman kullanılır

- Kullanıcı dış pazarlama yöneticisi veya pazarlama danışmanı olarak yeni bir müşteriyle çalışmaya başlıyorsa
- Bir kurucunun ekibiyle veya yatırımcılarıyla paylaşabileceği 12 aylık bir pazarlama yol haritasına ihtiyacı varsa
- Ekip dağınık pazarlama işlerini (SEO araştırması, marka sesi belgeleri, denetim bulguları, ilk kullanım analizleri) tek ve tutarlı bir plana toplamak istiyorsa
- Kullanıcı açıkça "pazarlama planı", "büyüme planı", "GTM planı", "AARRR planı" veya "90 günlük + 12 aylık pazarlama yol haritası" istiyorsa
- Daha önce puanlanmış bir mevcut durum denetiminin bir eylem planına sıralanması gerekiyorsa
- Sabit ekip ve bütçeyle hangi işin önce yapılacağına karar verilecekse

**Kullanma:** Tek bir kanal için taktik uygulama belgesi isteniyorsa o kanalın skill'ini kullan (`pazarlama:eposta-akislari`, `pazarlama:reklam-yonetimi`, `pazarlama:seo-denetimi`, `pazarlama:ilk-kullanim` vb.). Yalnız fikir isteniyor, plana bağlanmak istenmiyorsa `pazarlama:pazarlama-fikirleri`.

## Nasıl çağrılır

Doğal dille ("X için pazarlama planı hazırla") veya Claude Code'da eklenti skill'i olarak müşteri adı ya da alan adıyla:

```
/pazarlama:pazarlama-plani {musteri-adi-veya-alan-adi}
```

Örnekler: `/pazarlama:pazarlama-plani ornek-saas`, `/pazarlama:pazarlama-plani ornekmagaza.com`, ad verilmezse müşteri adı sorulur.

Çağrıldığında skill `~/pazarlama-planlari/{musteri-slug}/ilerleme.md` dosyasını okur ve `references/yontem.md` Adım 1.1.2'deki durum makinesine göre kaldığı yerden devam eder (yeni → BAŞLANGIÇ → İNCELEME → TAMAMLAMA → tamamlandı). Tamamlanmış planların üzerine asla sessizce yazılmaz; kullanıcıya v{N+1} olarak gözden geçirmek mi, sıfırdan başlamak mı, yoksa bir bölümü yeniden açmak mı istediği sorulur.

**Yol güvenliği.** `{musteri-slug}` yalnız müşteri adından üretilir: küçük harf, Türkçe harfler İngilizce karşılıklarına (ç→c, ğ→g, ı→i, ö→o, ş→s, ü→u; ayrıntı `pazarlama:seo-denetimi` → `references/turkce-seo.md`), `[a-z0-9-]` dışındaki her karakter atılır. `..`, `/` ve mutlak yollar reddedilir; `~/pazarlama-planlari/` dışında hiçbir şey okunmaz veya yazılmaz. Ortak kullanılan bir bilgisayarda bu, bir müşterinin planının ve verisinin başka bir müşterinin bağlamına sızmasını önler.

## Türkiye'de önce bilinmesi gerekenler

- **Bütçe oranla yazılır.** Enflasyon mutlak TL tutarlarını birkaç ayda eskitir. Bütçeyi gelirin veya cironun oranı olarak ver; mutlak TL gerekiyorsa tarih notu ("Aralık 2026 itibarıyla") ve KDV dâhil/hariç bilgisiyle yaz, çeyreklik değerlendirmede güncelle. Büyüme hedeflerini nominal TL'nin yanında müşteri sayısı, sipariş adedi veya fiyat artışından arındırılmış gelirle de izle. Ayrıntı: `references/butce-planlama.md`.
- **Kanal karışımı Türkiye'ye göre kurulur.** Pazaryerleri, WhatsApp, Instagram, Google (arama, alışveriş, Haritalar) ve yerel kanallar çoğu müşteride planın merkezindedir (aşağıda "Türkiye kanal karışımı").
- **Takvim Türkiye takvimidir.** Ramazan ve Kurban Bayramı her yıl kayar; Kasım indirim dönemi (11.11, Efsane Cuma / Black Friday), yılbaşı, özel günler, okul dönemi ve B2B yıl sonu bütçe dönemi 12 aylık görünüme yerleştirilir. Tablo: `references/plan-sablonu.md` → 10. bölüm.
- **Yasal hazırlık planın ön koşuludur.** SMS, e-posta veya WhatsApp kampanyası, form ve bülten, yeniden hedefleme ve dönüşüm takibi, mesafeli satış ve abonelik içeren her hamle; İYS kaydına, ticari ileti onayına, KVKK aydınlatma metnine, çerez onayına ve satış sözleşmelerine dayanır. Durum `.agents/urun-pazarlama.md` → "Yasal hazırlık" bölümünden okunur (`pazarlama:urun-pazarlama`); "yok" veya "bilinmiyor" olan her madde 90 günlük planın ilk iki haftasına iş ve 13. bölüme açık karar olarak girer. Kurallar: `pazarlama:pazarlama-mevzuati` (bkz. `references/iys-ticari-ileti.md`, `references/kvkk.md`, `references/tuketici-ve-abonelik.md`). Hukuki tavsiye değildir.
- **Düzenlenmiş sektörde kanal seçimi baştan kısıtlıdır.** Bahis ve şans oyunları, kripto varlık, sağlık, ilaç ve takviye gıda, alkol, tütün, finans, sigorta, avukatlık ve emlakta kesin hüküm verme; `pazarlama:pazarlama-mevzuati` (bkz. `references/sektorel-kisitlar.md`). Hukuki tavsiye değildir. Yasa dışı bir faaliyetin (ör. lisanssız bahis) pazarlama planı hazırlanmaz.
- **Vergi ve fatura notları bağlantıyla verilir.** Reklam faturasındaki vergi kalemleri için `pazarlama:reklam-yonetimi`; pazaryeri vergi kesintisi için `pazarlama:pazarlama-mevzuati` (bkz. `references/pazaryeri-ve-vergi.md`); doğrulanmamış vergi konuları için aynı skill'deki `references/teyit-gerekenler.md`. Planda oran ve tutar uydurulmaz; mali konular muhasebeciyle teyit edilir.

## Üç aşama

Bu üç aşama kapsamlı plan içindir. Küçük işletmeye kısa uygulama planı hazırlarken (bkz. "Plan ne kadar kapsamlı olmalı") aşamaları tek cevapta, kısaca yürüt: eksik bilgiyi makul varsayımla tamamla ve varsayımlarını planın başında yaz.

Tam iş akışı `references/yontem.md`'de. Kısa özet:

### 1. aşama: BAŞLANGIÇ (araştırma + bilgi toplama)

Müşteriyle ilgili bütün materyalleri oku. Bağlı araçlardan veri çek (Search Console, GA4, ödeme altyapısı paneli, App Store Connect ve Google Play Console, pazaryeri satıcı paneli, e-posta aracı vb.; MCP veya API bağlıysa doğrudan, değilse panel dışa aktarımıyla). Yapılandırılmış bilgi toplamayı yap: müşteriye genel bakış, ICP, bugünkü huni, finansman, ekip, pazarlama bütçesi, aktif kanallar, daha önce yapılanlar, süren işler, takılan işler, araç yığını, yasal hazırlık. `arastirma.md`'ye kaydet.

3. bölümün puanlama ölçütü olarak 17 başlıklı mevcut durum puanlamasını (`references/mevcut-durum-puanlamasi.md`) kullan; her başlığı eldeki materyale göre 0-5 puanla.

### 2. aşama: İNCELEME (13 bölümü tek tek, etkileşimli geçmek)

Her bölümün taslağını sohbette sun. Her bölüm için kullanıcı:
- Olduğu gibi onaylayabilir ("tamam", "sonraki")
- Değiştirebilir ("X'i Y yap")
- Gözlem ekleyebilir ("Z'yi de an")
- Derinleştirebilir ("bunu biraz aç")

Onaylanan her bölümü ilerledikçe kaydet. Skill kaldığı yerden devam edebilir: yarıda kalırsa aynı müşteriyle yeniden çağır, tamamlanmamış ilk bölümden devam eder.

### 3. aşama: TAMAMLAMA (derleme + doğrulama + paylaşma)

13 bölümü `nihai-plan.md`'de derle. Doğrulama turu yap: çapraz başvurular doğru mu (fikir numaraları, skill adları, araçlar), çıktıda bilgisayara özel yol var mı, marka sesi stratejik çerçevede kaydedilenle uyuşuyor mu, mevzuat noktaları rakamsız ve bağlantılı mı, TL tutarları tarihli mi.

İstenirse planı **gizli (private) bir GitHub deposunda** yayımlamayı öner; yalnız müşterinin planı o deponun üyeleriyle paylaşmaya açıkça izin vermesiyle. Planlar gizli bütçe, ölçüm ve finansman bilgisi içerir. Klonlamadan, kopyalamadan, commit veya push etmeden önce deponun gizli olduğunu doğrula ve müşteri iznini teyit et; biri eksikse veya doğrulanamıyorsa planı yerelde bırak ve engeli açıkla. Planda kişisel veri olmamalı (bkz. `references/yontem.md`, Adım 3.4).

## 13 bölümlük plan yapısı

Tam şablon `references/plan-sablonu.md`'de. Yapı:

1. **Yönetici özeti:** 3 büyük bahis, 90 günlük öncelikler, 12 ay sonundaki durum. Bir yatırımcı veya yönetim kurulu güncellemesine olduğu gibi aktarılabilecek biçimde yazılır.
2. **Stratejik çerçeve:** Kategori iddiası, özetlenmiş ICP, iş modeli mantığı, pazar kalitesi kapısı, pazarlık dışı marka sesi kuralları.
3. **Mevcut durum:** Ekip, bütçe, yapılanlar, süren işler, takılan işler, yasal hazırlık. 17 başlıklı puanlamayla puanlanır (`references/mevcut-durum-puanlamasi.md`).
4. **Edinme:** Bizi tanımayanlar nasıl haberdar oluyor? Bugünkü + planlanan + atlanan kanallar, 90 günlük ve 12 aylık hamleler, skill'ler ve araçlar.
5. **Aktivasyon:** Yeni kullanıcı onu dönüştüren deneyimi nasıl yaşıyor? İlk kullanım, ilk oturum, uygulama mağazası veya kayıt, ödeme duvarı, e-ticarette ilk sipariş ve ödeme sayfası.
6. **Elde tutma:** Dönüşen kullanıcı nasıl kalıyor ve derinleşiyor? Yaşam döngüsü akışları (e-posta, SMS, WhatsApp), iptali önleme, geri kazanma, pazarlama aracı olarak destek.
7. **Tavsiye:** Kalan kullanıcılar nasıl yeni kullanıcı getiriyor? Elçi, satış ortaklığı, rehber ağları, ağızdan ağıza mekanikler.
8. **Gelir:** Fiyat, paketleme, ek satış, paketler, donanımdan yazılıma geçiş, B2B sözleşme değeri, birim ekonomisi.
9. **90 günlük yol haritası:** 1-2. haftalar (Engelleri kaldır), 3-4. haftalar (Temel), 5-8. haftalar (Hız), 9-12. haftalar (Katlan). AARRR etiketli, sorumlusu atanmış.
10. **12 aylık görünüm:** Finansman aşaması kilitlerine ve Türkiye takvimine bağlı çeyreklik kilometre taşları.
11. **Pazarlama operasyon yığını:** Her AARRR aşamasına eşlenmiş pazarlama skill'leri ve bağlı araçlar (MCP/API). Finansman aşamasına göre açılan yetenekler, ekip ve ajans modeli.
12. **Taktik fikir bankası:** `pazarlama:pazarlama-fikirleri`'ndeki 139 fikrin hepsi AARRR'ye ve müşteriye özgü duruma göre eşlenir (Şimdi / Ç2 / Ç3+ / Ç4+ / Atla), fikrin Türkiye durumuyla birlikte.
13. **Ölçüm, RACI, açık kararlar, ekler:** Kuzey yıldızı ölçütü, aşamaya göre öncü göstergeler, RACI tablosu, engelleyen kararlar, derin belgelere bağlantılar. Ölçüm ayrıntısı: `references/olcum-cercevesi.md`.

## AARRR çerçevesi

AARRR, eski "kanallar ve taktikler" yaklaşımının yerini alır; çünkü her önerinin huni aşamasıyla etiketlenmesini zorunlu kılar ve bu, planı öncelik sırasıyla uygulanabilir yapar.

Tam özet `references/aarrr-cercevesi.md`'de. Kısa kural:

- **Edinme** = tanımayanlar → haberdar (huninin üstü)
- **Aktivasyon** = haberdar → değer gördüğü ilk deneyim (kayıt, ilk kullanım, ilk oturum, ilk sipariş)
- **Elde tutma** = tekrar gelen kullanıcılar (yaşam döngüsü, iptali önleme, kullanımı derinleştirme)
- **Tavsiye** = kalan kullanıcılar → yeni kullanıcı getirir (programlar, viral mekanikler)
- **Gelir** = para kazanma (fiyat, ek satış, paketler, sözleşme değerini büyütme)

Marka ve içerik ayrı bir AARRR aşaması sayılmaz; her aşamayı keser ve hepsine hizmet eder.

Plan aşama ölçütlerini tanımlarken her oran, kapanmış aynı pencereleri böler: aktivasyon oranı yalnız gözlem penceresi bitmiş dönem gruplarını sayar. Penceresi süren bir deneme başarısız sayılmaz, beklemededir; paydaya girmez ve "beklemede" diye etiketlenir.

## Pazarlama bir yatırımdır: kuzey yıldızı çerçevesi

AARRR plana *yapısını* verir. Bu bölüm ise *omurgasını* verir. Her plan, aşağıdakilere inanan biri tarafından yazılmış gibi okunmalı; yönetici özeti ve stratejik çerçeve bunu yansıtmalı.

Corey Haines'in *Founding Marketing* kitabından (1. bölüm) uyarlanmıştır (orijinal pakete göre).

- **Pazarlama yatırım gibidir.** Planı **katlanan bir portföy** olarak ele al; bir kampanya takvimi olarak kurma. Tek seferlik sıçramalar yerine alıp tutulacak varlıklar seç (SEO içeriği, bülten, topluluk, tavsiye döngüsü). Çeşitlendir; hiçbir kanal planı tek başına taşımaz. Piyasada uzun süre kalmak, doğru anı kollamaktan iyidir.
- **Sihirli değnek yok, yüz küçük altın tanesi var.** Büyümeyi tek başına çözen bir hamle yoktur. Plan, birçok küçük ve katlanan varlığı üst üste koyarak kazanır. *Tek çözüm* olmayı vaat eden her öneriden şüphelen.
- **Bir varlık, birçok getiri.** İyi yapılmış tek bir varlık portföyün geneline getiri sağlamalı: merkez bir içerik aramada sıralanır, geri bağlantı kazanır, bülteni besler, sosyal medyaya malzeme olur, konferans konuşmasına dönüşür. Hamleleri sıralarken (4-9. bölümler) en çok yeniden kullanılan varlıkları öne al.
- **İlgi satın alınmaz, hak edilir.** Dikkati, dikkat edilmeye değer olarak kazanırsın; esir bir kitleye para vererek ulaşamazsın. Pazarlama **belirlenimci değildir**: aynı girdi aynı çıktıyı garanti etmez. Bu yüzden plan bir bahis portföyü yürütür ve işe yarayana ağırlık verir.
- **Umut bir strateji değildir.** Plandaki her hamle mekanizmasını ve öncü göstergesini adlandırır. "Daha çok paylaşalım, belki tutar" bir plan kalemi olamaz. Bir hamle ölçülebilir bir şeye bağlanamıyorsa onu kapatma ölçütü olan bir deney olarak adlandır.

### Pazar kalitesi kapısı: sorunun büyüklüğü × sıklığı

*Nasıl* pazarlanacağını planlamadan önce *neyin* pazarlandığını kontrol et. Ürünün çözdüğü temel sorunu iki eksende puanla:

- **Büyüklük:** sorun ortaya çıktığında ne kadar acı veriyor, ne kadar değerli? (küçük → büyük)
- **Sıklık:** müşteri onu ne sıklıkla hissediyor? (nadir → sürekli)

|  | **Düşük sıklık** | **Yüksek sıklık** |
|---|---|---|
| **Büyük sorun** | Kazanılabilir ama akılda kalmak pahalı (uzun satış döngüsü, yeniden hedeflemeye dayanır) | **En iyi çeyrek; burada kur.** Büyük + sık = pazarlama katlanır |
| **Küçük sorun** | En zayıf; ilgi veya harcamayı haklı çıkarmak zor | Alışkanlık yaratır ama fiyat yüzünden kolay terk edilir; güçlü elde tutma gerekir |

Bunu **2. bölümde (Stratejik çerçeve) stratejik bir kapı** olarak kullan: ürünün hangi çeyrekte olduğunu adlandır. Büyük ve sık sorunlar katlanan portföy yaklaşımını en çok ödüllendirir. Ürün zayıf bir çeyrekteyse bunu açıkça söyle: gerçekçi CAC'ı, kanal karışımını ve bütçe hesabını kısıtlar; üstü örtülmez, 13. bölümün açık kararlarına girer.

Kapı "bu pazar yeterince büyük mü?" sorusunu doğurursa pazarı TAM/SAM/SOM ile ölç: dört üçgenleme yöntemi (aşağıdan yukarı, aramaya dayalı, rakibe dayalı, kanala dayalı), 10 etkenli çekicilik puan kartı ve tek kesin sayı yerine güven etiketli aralıklar ([references/pazar-buyuklugu.md](references/pazar-buyuklugu.md)). Türkiye verisinde yalnız resmî kaynakları (TÜİK gibi) kaynağıyla kullan; sayı uydurma.

## Mevcut durum puanlaması

Planın "Mevcut durum" bölümü, müşteriyi 17 başlıklı puanlamayla değerlendirir. Tam ölçüt `references/mevcut-durum-puanlamasi.md`'de; tek doğru kaynak odur, dışarıdaki bir skill'den türetilmemiştir.

Kullanıcının elinde ayrı puanlanmış bir denetim varsa o puanları doğrudan 3. bölüme al. Yoksa eldeki materyalden puanla ve ekip daha iyi verisi olan yerde itiraz edebilsin diye bölüm başlığına "materyalden puanlandı" yaz.

## Türkiye kanal karışımı

Kanalları seçerken müşteri tipine göre şu tabloyla başla; sayısal pay veya platform istatistiği uydurma, müşterinin kendi verisine bak.

| Kanal | Kimde öne çıkar | AARRR rolü | Skill |
|---|---|---|---|
| Pazaryerleri (Trendyol, Hepsiburada, n11, Amazon.com.tr, Çiçeksepeti, Pazarama) | E-ticaret satıcısı, donanım | Edinme + Gelir | `pazarlama:pazaryeri-listeleme` |
| Kendi e-ticaret sitesi (ikas, Ticimax, IdeaSoft, T-Soft, Shopify vb.) | E-ticaret satıcısı | Aktivasyon + Gelir + Elde tutma | `pazarlama:donusum-optimizasyonu`, `pazarlama:site-mimarisi` |
| WhatsApp (sipariş, destek, bilgilendirme ve izinli kampanya) | KOBİ, e-ticaret, hizmet | Aktivasyon + Elde tutma | `pazarlama:sms-ve-whatsapp` |
| Instagram (vitrin, Reels, DM'den satış), TikTok, YouTube | Tüketiciye satan herkes | Edinme | `pazarlama:sosyal-medya`, `pazarlama:video`, `pazarlama:etkileyici-pazarlama` |
| Google Arama, Alışveriş ve Merchant Center | Hemen herkes | Edinme | `pazarlama:seo-denetimi`, `pazarlama:reklam-yonetimi` |
| Google İşletme Profili, Haritalar ve yorumlar | KOBİ, yerel hizmet, şubeli perakende | Edinme + Tavsiye | `pazarlama:seo-denetimi`, `pazarlama:programatik-seo` |
| Meta reklamları (WhatsApp'a tıklama reklamları dâhil) | E-ticaret, mobil uygulama, KOBİ | Edinme | `pazarlama:reklam-yonetimi`, `pazarlama:reklam-kreatifi` |
| Uygulama mağazaları (App Store, Google Play) | Mobil uygulama | Edinme + Aktivasyon | `pazarlama:uygulama-magazasi` |
| LinkedIn ve hedefli giden erişim | SaaS, B2B, ajans ve danışman | Edinme | `pazarlama:sosyal-medya`, `pazarlama:musteri-adayi-bulma`, `pazarlama:soguk-eposta` |
| E-posta ve SMS (İYS onayıyla) | Hemen herkes | Elde tutma + Aktivasyon | `pazarlama:eposta-akislari`, `pazarlama:sms-ve-whatsapp` |
| Türk teknoloji ve iş medyası, sektör yayınları | SaaS, girişimler, B2B | Edinme | `pazarlama:halkla-iliskiler`, `pazarlama:dizin-kayitlari`, `pazarlama:lansman` |
| Fuar, sektör dernekleri, odalar, yerel etkinlikler | B2B, üretici KOBİ, ajans | Edinme | `pazarlama:etkinlikler`, `pazarlama:ortak-pazarlama` |
| Şikayetvar ve pazaryeri/uygulama yorumları | Tüketiciye satan herkes | Elde tutma + Tavsiye | `pazarlama:abone-kaybi`, `pazarlama:pazaryeri-listeleme` |

WhatsApp, telefon ve mağaza içi satışın hangi kanaldan geldiği çoğu zaman kaydedilmez; bunu 1. çeyreğin ölçüm işi yap (`pazarlama:atif-modeli`).

## Plan bileşenlerinin skill eşlemesi

Bu plan entegrasyon skill'idir: plandaki her hamle onu uygulayacak skill'i adlandırır. 4-8. bölümlerdeki "Skill'ler ve araçlar" alt bölümleri ve 11. bölüm bu tabloyla başlar.

| Plan bileşeni | Uygulayan skill |
|---|---|
| Konumlandırma, ICP, marka sesi, işletme bilgisi dosyası, yasal hazırlık durumu (2-3. bölümler) | `pazarlama:urun-pazarlama` |
| Müşterinin dili, görüşmeler, anketler (2. bölüm) | `pazarlama:musteri-arastirmasi` |
| Rakiplerin profili ve büyüme hamleleri (2. ve 4. bölümler) | `pazarlama:rakip-profili`, `pazarlama:rakip-buyume-analizi` |
| Mesajın ve teklifin psikolojisi | `pazarlama:pazarlama-psikolojisi` |
| Zor bir karara birkaç uzman gözüyle bakmak (13. bölüm açık kararları) | `pazarlama:pazarlama-kurulu` |
| SEO, Türkçe arama, yapay zekâ aramaları (4. bölüm) | `pazarlama:seo-denetimi`, `pazarlama:yapay-zeka-seo`, `pazarlama:programatik-seo`, `pazarlama:site-mimarisi`, `pazarlama:yapisal-veri` |
| İçerik planı ve Türkiye içerik takvimi | `pazarlama:icerik-stratejisi` |
| Geri bağlantı, karşılaştırma sayfaları, ücretsiz araçlar, lead mıknatısları | `pazarlama:baglanti-kazanma`, `pazarlama:karsilastirma-sayfalari`, `pazarlama:ucretsiz-araclar`, `pazarlama:lead-miknatisi` |
| Sosyal medya, video, görsel, etkileyiciler, topluluk | `pazarlama:sosyal-medya`, `pazarlama:video`, `pazarlama:gorsel`, `pazarlama:etkileyici-pazarlama`, `pazarlama:topluluk-pazarlama` |
| Ücretli reklam ve kreatif (4. bölüm, bütçe açılınca) | `pazarlama:reklam-yonetimi`, `pazarlama:reklam-kreatifi` |
| Pazaryeri mağazası, uygulama mağazası | `pazarlama:pazaryeri-listeleme`, `pazarlama:uygulama-magazasi` |
| Basın, dizinler, lansman, etkinlik, ortak pazarlama | `pazarlama:halkla-iliskiler`, `pazarlama:dizin-kayitlari`, `pazarlama:lansman`, `pazarlama:etkinlikler`, `pazarlama:ortak-pazarlama` |
| B2B müşteri adayı bulma ve soğuk erişim | `pazarlama:musteri-adayi-bulma`, `pazarlama:soguk-eposta` |
| Kayıt, ilk kullanım, ödeme duvarı (5. bölüm) | `pazarlama:kayit-akisi`, `pazarlama:ilk-kullanim`, `pazarlama:odeme-duvari` |
| Dönüşüm optimizasyonu, açılır pencereler, metin ve düzelti | `pazarlama:donusum-optimizasyonu`, `pazarlama:acilir-pencereler`, `pazarlama:metin-yazarligi`, `pazarlama:metin-duzeltme` |
| Yaşam döngüsü akışları, SMS ve WhatsApp, iptali önleme (6. bölüm) | `pazarlama:eposta-akislari`, `pazarlama:sms-ve-whatsapp`, `pazarlama:abone-kaybi` |
| Tavsiye ve satış ortaklığı programı (7. bölüm) | `pazarlama:tavsiye-programi` |
| Fiyat, teklif ve kampanya, satış materyali, gelir operasyonları (8. bölüm) | `pazarlama:fiyatlandirma`, `pazarlama:teklif-tasarimi`, `pazarlama:satis-destegi`, `pazarlama:gelir-operasyonlari` |
| Ölçüm, dönüşüm takibi, atıf, A/B testi (13. bölüm) | `pazarlama:analitik`, `pazarlama:donusum-takibi`, `pazarlama:atif-modeli`, `pazarlama:ab-testi` |
| Fikir bankası (12. bölüm) | `pazarlama:pazarlama-fikirleri` |
| Planı haftalık ve aylık tekrarlayan işlere çevirmek | `pazarlama:pazarlama-donguleri` |
| İYS, KVKK, reklam, indirim, çekiliş, abonelik, telif, sektör kısıtları | `pazarlama:pazarlama-mevzuati` |

Plan, hangi skill'in hangi aşamaya hizmet ettiği konusunda **görüş sahibidir**. Ayrıntılı aşama-skill-araç eşlemesi operasyon yığını eşlemesindedir ([references/operasyon-yigini.md](references/operasyon-yigini.md)).

## Pazarlama operasyon yığını

Dış pazarlama yöneticisi tarzı bir planı genel bir pazarlama planından ayıran budur. Plan yalnız *neyin* yapılacağını söylemez; *hangi skill'lerin ve araçların* onu uygulayacağını da söyler.

Orijinal pakete göre küçük bir ekip + dış pazarlama yöneticisi + pazarlama skill'leri + bağlı araçlar, geleneksel bir pazarlama biriminin çok daha kalabalık bir kadroyla çıkardığı işi çıkarabilir. Plan bu yığını AARRR aşaması aşaması açıkça göstermeli. Araç adı geçen her yerde aracın müşteride gerçekten bağlı olup olmadığı yazılır ("bağlı" / "ileride").

## Finansman aşaması kilitleri

Her plan, "finansman kapanınca veya bütçe açılınca ne değişir" mantığını açıkça içermeli. Bu, planı yatırımcı dostu (yatırım turunun ortasındaki kurucular ne satın aldıklarını görür) ve operasyonel olarak dürüst yapar (tur kapanmadan ücretli kanala büyük bütçe harcanabilecekmiş gibi davranılmaz).

Orijinal paketteki standart kademeler (tutarlar orijinalde dolar cinsindendir; TL'ye kurla çevirip sabitleme, gelir oranıyla ve eldeki finansmanla bağla):
- **Kendi kaynağı / pre-seed:** toplam pazarlama harcaması küçük; yalnız organik
- **Tohum (seed) turu kapanınca:** ilk ücretli test bütçesi; ilk pazarlama işe alımı
- **Tohum yatırımının kullanılması:** ücretli kanal ölçeklenir; ikinci pazarlama işe alımı
- **A serisi:** performans + içerik + tasarımcı; yurt dışı açılımı değerlendirilir
- **B serisi ve sonrası:** marka kampanyaları, halkla ilişkiler ajansı, tam kadro pazarlama birimi

Bunları dayanak olarak kullan ve kategoriye göre ayarla (tüketici uygulamaları ve e-ticaret daha çok harcayabilir; derin teknoloji B2B daha az harcayabilir). Kendi kaynağıyla büyüyen KOBİ'de ve e-ticaret satıcısında kademe yatırım turuyla değil, ciro, sezon ve katkı payıyla açılır: bütçe gelirin oranı olarak büyür. Kademelerin ayrıntısı ve müşteri kategorisine göre ayarlar: [references/finansman-asamalari.md](references/finansman-asamalari.md).

## Bütçeyi sistemli belirlemek

Finansman kademeleri *hangi aralıkta olunduğunu* söyler. Gerçek sayıyı savunulabilir biçimde belirlemek için iki yöntemden birini kullan (ayrıntı `references/butce-planlama.md`):

1. **Gelire dayalı (orijinal pakete göre yıllık gelirin %5-40'ı):** rahatça harcanabilecek tutardan başla, ondan çıkacak geliri tahmin et. Geçmiş CAC verisi varsa en iyisi.
2. **Hedefe dayalı:** bütçeyi gelir hedefinden geriye hesapla. Önce mevcut tabandan elde tutulacak geliri çıkar, kalan açığı yeni müşterinin elde tutulan yıllık gelirine böl, CAC ile çarp. Yatırım almaya hazırlanırken veya hedef sabitse en iyisi.

Her zaman üstüne **%10-20 deneme bütçesi** ekle. Ana bağımlılık CAC'tır; deneme katmanı, bugünkü kanal düzleşmeden önce bir sonraki kanala yapılacak yatırımı finanse eder.

Girişim sermayeli, A serisi ve sonrası müşterilerde 12 aylık görünümü **3-3-2-2-2 kuralına** göre konumla (orijinal pakete göre yaklaşık 1 milyon dolar ARR'den sonra ilk iki yıl 3 kat, sonraki yıllar 2 kat). TL gelirde bu çarpanlar enflasyondan arındırılmış büyümeye uygulanır.

## Büyüme örüntüleri

Yatırımcı sunumları hokey sopası gösterir. Gerçek büyüme, aralarında düzlükler olan bir dizi S-eğrisidir. Tam çerçeve: [references/buyume-oruntuleri.md](references/buyume-oruntuleri.md). Plana etkileri:

- **Aşamayı belirlemek:** Orijinal paket abonelik yazılımı için üç aşama tanımlar: zorlu ilk dönem, tehlikeli orta bölge ve hızlanma (eşikler orijinalde dolar cinsinden ARR ile, her biri bir öncekinin yaklaşık on katı). TL ile çalışıyorsan eşikleri kurla çevirip sabitleme; aşamayı ölçek sıçramasıyla ve o aşamanın bağlayıcı kısıtıyla tanımla. 3. bölüm bugünkü aşamayı adlandırır; 10. bölüm bir sonrakini sıralar.
- **Doğrusal ve basamaklı büyüme:** Sağlıklı büyümenin çoğu doğrusaldır (her ay öngörülebilir eklemeler), araya basamaklar girer (kurumsal paket, yeni segment, kanalda atılım). Plan ikisini de dürüstçe anlatır, üstel büyüme vaat etmez.
- **S-eğrilerini katmanlamak:** Kanal × Ürün × Pazar. Bir sonraki S-eğrisine bugünkü hâlâ büyürken başla. Tek bir eğriyi tavanına kadar sürmek aylarca süren düzlükler üretir.
- **70/20/10 kaynak dağılımı:** Planın emeğini ve bütçesini bugünkü (%70), sonraki (%20) ve deneysel (%10) işlere böl ki bugünkü düzleşmeden önce sonraki eğri finanse edilmiş olsun.
- **Haftalık izleme:** Öncü göstergeleri her hafta gözden geçir, düzleşme sinyallerini izle. Düzleşen bir eğri, ağırlığı bir sonrakine kaydırmanın işaretidir; bugünküne daha çok yüklenmenin değil.

## Ekip ve ajans modeli

Strateji şirket içinde kalır. Uygulama dışarıya verilebilir, çoğu zaman da verilmelidir. Tam çerçeve: [references/ekip-ve-ajans-modeli.md](references/ekip-ve-ajans-modeli.md). Her plan için üç sonuç:

1. **İlk işe alım bir strateji uzmanıdır, uygulayıcı değil.** **π-biçimli bir pazarlamacı** (iki derin uzmanlık) ara. Kaldıracı yüksek eşleşmeler: Ürün Pazarlaması + Büyüme Pazarlaması, Ürün Pazarlaması + İçerik Pazarlaması, Büyüme Pazarlaması + İçerik Pazarlaması.
2. **Unvanı temkinli ver.** İlk pazarlama işe alımı neredeyse her zaman Yönetici veya Lider unvanını taşır; Pazarlama Direktörü veya CMO değil. Şişirilmiş unvanlar, şirket büyüdüğünde organizasyonu köşeye sıkıştırır.
3. **Uygulama için serbest çalışanları ve küçük uzman ajansları kullan.** A serisi öncesindeki şirketlerin çoğu dışarıya verdiği işin neredeyse tamamında tek tek serbest çalışanlara dayanmalı; ajans ilişkileri şirket büyüme ve ölçek aşamalarına geçtikçe derinleşir. Dışarıyla müşteri verisi paylaşılıyorsa veri işleme ve KVKK: `pazarlama:pazarlama-mevzuati` (bkz. `references/kvkk.md`). Hukuki tavsiye değildir.

## Her planın özelleştirmesi gerekenler

Genel bir plan başarısız bir plandır. Her plan şunlara göre açıkça özelleştirilir:

1. **Bugünkü pazarlama bütçesi:** kalem kalem aylık tutar (reklam, araçlar, personel, ajans ve danışman ücretleri), tarih notlu ve KDV dâhil/hariç bilgili; gelire oranı. Ayrıca harmanlanmış CAC (maaşlar, içerik maliyeti, araçlar, ajans ücretleri dâhil; yalnız reklam harcaması değil).
2. **Birim ekonomisi:** ARPC, yıllık elde tutma oranı, LTV; e-ticarette AOV, sipariş sıklığı ve katkı payı. Bunlar 8. ve 10. bölümlerdeki bütçe hesabını besler.
3. **Ekip yapısı ve pazarlama yüzeyi:** pazarlamaya dokunan herkes ve neyin sahibi olduğu. Stratejik sahip (varsa) π-biçimli mi, T-biçimli mi, yalnız uygulayıcı mı?
4. **Müşterinin bugün yaptıkları:** kanal kanal, durumuyla (çalışıyor / çalışmıyor / belirsiz).
5. **Daha önce yaptıkları ve anılması gerekenler:** geçmiş lansmanlar, basında yer alma, içerik, ortaklıklar. Ekibin gurur duyduğu işi yok sayan bir plan yazma.
6. **Büyüme aşaması:** her aşamanın kendi bağlayıcı kısıtı vardır.
7. **Gelecek finansman kilometre taşları:** bir sonraki tur, kredi veya yoğun sezon ne zaman; hangi bütçe kademesini açıyor; hangi yetenek devreye giriyor (ilk işe alım, ücretli kanallar, ajans ilişkisi).
8. **Hamlelere eşlenmiş pazarlama skill'leri:** AARRR bölümlerindeki her hamle onu uygulayacak `pazarlama:<ad>` skill'ini adlandırır.
9. **Uygulamayı mümkün kılan araç bağlantıları:** her hamle, işe alım yapmadan onu yapılabilir kılan aracı adlandırır.
10. **Yasal hazırlık durumu ve Türkiye takvimi:** eksik yasal hazırlık maddeleri ilk iki haftada; yoğun dönemler 12 aylık görünümde.

BAŞLANGIÇ'ta bunlardan herhangi birini teyit edemezsen 13. bölümün "Açık kararlar" listesine yaz; asla üstünden geçme. **CAC'ın bilinmemesi en yüksek etkili açık karardır**; her gelir projeksiyonu ona bağlıdır.

## Sık görülen müşteri tipleri

Plan yapısı aynı kalır. Değişenler (ayrıntı `references/musteri-tipleri.md`):
- **KOBİ ve yerel hizmet işletmesi:** Edinme Google İşletme Profili, yerel arama, Instagram ve WhatsApp'a dayanır. Aktivasyon = ilk temas → teklif veya randevu. Elde tutma = hatırlatma ve bakım iletileri. Tavsiye = yorumlar ve ağızdan ağıza. Gelir = paket ve üyelik.
- **E-ticaret satıcısı (site + pazaryeri):** Edinme pazaryeri içi görünürlük, ücretli sosyal medya, Google Alışveriş ve etkileyicilere dayanır. Aktivasyon = ilk sipariş ve ödeme sayfası. Elde tutma = satın alma sonrası akışlar ve tekrar satın alma. Tavsiye = hediye, yorum, kullanıcı içeriği. Gelir = AOV, sıklık ve kanal bazında katkı payı.
- **SaaS ve abonelik (çoğunlukla B2B):** Edinme SEO + içerik + giden erişim + LinkedIn'e dayanır. Aktivasyon = kayıt + deneme + ilk temel eylem. Elde tutma = ürün kullanımı + müşteri başarısı. Tavsiye = müşteri savunuculuğu, ortaklar. Gelir = genişleme / NRR.
- **Mobil uygulama (tüketiciye, abonelikli):** Edinme uygulama mağazası + ücretli sosyal medya + etkileyici + basına dayanır. Aktivasyon = ilk kullanım + ilk oturum + ödeme duvarı. Elde tutma = yaşam döngüsü e-postası + bildirim. Tavsiye = paylaşım mekanikleri. Gelir = abonelik, yıllık varsayılan, yükseltme.
- **Ajans, danışman ve profesyonel hizmet:** Edinme kurucunun görünürlüğü, başarı hikâyeleri ve yönlendirme ortaklarına dayanır. Aktivasyon = ilk görüşme → teklif → ilk proje. Elde tutma = projeden aylık hizmete geçiş. Tavsiye = memnun müşteri yönlendirmesi. Gelir = ürünleştirilmiş hizmet ve fiyat disiplini.

Orijinal paketteki diğer tipler (donanım + yazılım karma, iki taraflı pazaryeri girişimi, geliştirici aracı, derin teknoloji/klinik) aynı dosyada kısaca yer alır.

## Kalite çıtası

İyi bir planı genel bir plandan ayıran şeyler:

**İyi plan işaretleri:**
- Her hamle hizmet ettiği AARRR aşamasını adlandırıyor
- Her öneri müşterinin gerçek verisine (gerçek bütçesi, gerçek ekibi, gerçek kanalları) dayanıyor
- 90 günlük yol haritasında yalnız eylemler değil, sorumlular da var
- Finansman bölümü bir sonraki tur kapanınca neyin değiştiğini açıklıyor
- Operasyon yığını bölümü her hamle için belirli skill'leri ve araçları adlandırıyor
- Fikir bankası *yapmadığımız* şeyleri ve nedenini gösteriyor (gerekçeli atlananlar)
- Yönetici özeti tek başına okunabiliyor; bir yatırımcı güncellemesine aktarılabilir
- Açık kararlar üstünden geçilmemiş, açıkça yazılmış
- Yasal hazırlık eksikleri ilk iki haftaya konmuş; mevzuat noktaları rakamsız ve bağlantılı
- TL tutarları tarihli, bütçe gelire oranla da verilmiş; takvim Türkiye takvimi

**Kaçınılacak hatalar:**
- Taktikleri sıralamadan listelemek
- Ekibin bugünkü büyüklüğüyle yapamayacağı işleri önermek
- Tur kapanmadan ücretli bütçe varmış gibi davranmak
- Rahatsız edici ölçümleri (ör. iptal) açık karar olarak adlandırmak yerine geçiştirmek
- Somut hamlesiz genel ifadeler ("topluluk kur", "SEO'yu iyileştir")
- Marka sesini yok saymak; planın her bölümü müşterinin ses kurallarına ve hitabına uyar
- Planı müşterinin gerçekten ihtiyaç duymadığı skill'ler ve fikirlerle doldurmak
- Ekibin daha önce yaptığı işi anmamak
- İYS kaydı ve onay altyapısı yokken ileti kampanyası planlamak; nominal TL büyümesini gerçek büyüme gibi sunmak

## Çıktı biçimi

Son teslim tek bir Markdown dosyasıdır: `~/pazarlama-planlari/{musteri-slug}/nihai-plan.md`.

Başlıklar (`## 1. Yönetici özeti` vb.) Notion'a temiz yapıştırma için H2'dir. Her yapılandırılmış karşılaştırma için tablo kullan (RACI, fikir bankası, operasyon yığını). Fikir bankası için durum açıklaması ekle. Diğer bölümlere iç atıflar `§N` biçimindedir (ör. "Aktivasyon ayrıntısı için bkz. §5"). Türkçe metinde yapay zekâ kokan kalıplardan kaçın (`pazarlama:metin-yazarligi` → `references/yapay-zeka-kokusu.md`).

Beklenen uzunluk iki türe göre değişir:

- **Kısa uygulama planı (küçük işletmelerde varsayılan):** Tek şubeli, küçük veya tek kişilik bir işletme ve sohbet içinde istenen bir plan için yaklaşık 1.000-2.500 kelime. İçerik: hedef ve başarı ölçütü, aylık bütçenin kanallara dağılımı (tablo), hafta hafta yapılacaklar, ölçüm (neye bakılacak, ne zaman karar verilecek) ve kısa bir hukuki kontrol listesi. Dosyaya yazmak zorunlu değildir; cevabın kendisi plandır.
- **Kapsamlı plan (13 bölüm):** Kullanıcı isterse veya yatırım almış ya da ekip ve ajans yönetecek bir şirket için yaklaşık 8.000-12.000 kelime; yukarıdaki dosya düzeniyle.

İki türde de iç numaralar (fikir kataloğundaki fikir numarası, mevcut durum puanı, "açık karar" numarası, §N atıfları) kullanıcıya gösterilmez; gerekiyorsa sade adıyla anılır ("rakip yorumlarını toplamak" gibi).

## Plan başına dosya düzeni

```
~/pazarlama-planlari/
└── {musteri-slug}/
    ├── materyaller/       # Müşterinin verdiği dosyalar (sunum, denetim çıktısı, marka sesi belgesi vb.)
    ├── arastirma.md       # BAŞLANGIÇ'ta yazılan araştırma kaydı
    ├── ilerleme.md        # Durum makinesi: aşama, güncel bölüm, onaylanan dosyalar, plan sürümü
    ├── bolumler/
    │   ├── 01.md          # Onaylanan her bölüm ayrı dosya olarak kaydedilir
    │   └── ...            # Başında sıfırla, sırayla dizilsin diye
    └── nihai-plan.md      # Derlenmiş teslim dosyası (TAMAMLAMA çıktısı)
```

`ilerleme.md`'nin tam şeması ve kaldığı yerden devam etme karar ağacı `references/yontem.md` Adım 1.1.1 ve 1.1.2'de.

## BAŞLANGIÇ'ta sorulacak en önemli sorular

Tam bilgi toplama listesi `references/yontem.md`'de. En önemlileri:

1. **Finansman durumu:** Şirket nasıl finanse ediliyor (kendi kaynağı, kredi, hibe, yatırım turu)? Bugüne kadar ne toplandı? Aylık nakit yakma? Kalan süre? Yaklaşan tur ve zamanlaması?
2. **Ekip:** Pazarlamaya dokunan herkes kim? Her biri neyin sahibi? Boşluklar nerede?
3. **Bütçe:** Bugünkü aylık pazarlama harcaması, reklam, araçlar, ajans ve personel kırılımıyla (KDV dâhil/hariç)? Bir sonraki tur veya sezonla hangi bütçe açılıyor?
4. **Satış kanalları ve aktif pazarlama kanalları:** Nerede satıyorsunuz (site, pazaryeri, uygulama mağazası, WhatsApp, mağaza)? Bugün ne çalışıyor, ne çalışmıyor, ne hiç denenmedi?
5. **Daha önce yapılanlar:** Bu planın anması gereken geçmiş kampanyalar, lansmanlar, içerikler, basın anları?
6. **Süren işler:** Taslağı hazır ama yayımlanmamış ne var? Her birini ne engelliyor?
7. **Araç yığını:** Neler bağlı? E-posta ve otomasyon aracı, SMS sağlayıcısı, WhatsApp Business? E-ticaret altyapısı, ödeme altyapısı (iyzico, PayTR vb.), App Store Connect / Google Play Console, pazaryeri paneli? GA4, Search Console, ürün analitiği? GitHub, Notion, Figma?
8. **Yasal hazırlık:** İYS kaydı ve ticari ileti onayı, KVKK aydınlatma metni, çerez onayı, mesafeli satış, abonelik iptal yolu var mı? Ürün düzenlenmiş bir sektörde mi?
9. **Beta mı, genel kullanımda mı?** Ürün betadaysa genel kullanıma açılış ne zaman? Kontenjan? Hangi kapılar var?
10. **Bu çeyrek düzeltilmesi gereken en önemli şey:** kurucunun görüşü.
11. **Bu çeyrek görmezden gelinmesi gereken en önemli şey:** önemli görünen ama olmayan.

## Plan ne kadar kapsamlı olmalı

Kapsamı işletmeye göre seç. Tek şubeli, küçük veya tek kişilik bir işletmede varsayılan **kısa uygulama planıdır** (bkz. "Çıktı biçimi"): işletme sahibi planı okuyup bu hafta uygulayabilmelidir; 13 bölümlük bir belge onun için kullanılmaz. Yatırım almış veya ekip ve ajans yönetecek bir şirkette ya da kullanıcı kapsamlı plan istediğinde kapsamlı ol: kurucular planı ekipleri ve yatırımcılarıyla paylaşır; orada kısalık sahte bir tasarruftur ve doğru yapıda 10.000 kelimelik bir plan, operasyon yığınını veya fikir bankasını atlayan 3.000 kelimelik bir plandan daha işe yarar.

Yine de doldurma. Her bölüm **yoğun olmalı, şişkin değil**. Bir bölümün söyleyecek bir şeyi yoksa bunu açıkça yaz: "Ç4+: uzun vade, bu 12 aylık planın kapsamı dışında" dürüst ve işe yarar bir cümledir.

## Ton üzerine

Bu plan; keskin zekâlı, meşgul ve pazarlama jargonuna kuşkuyla bakan kurucular için yazılır. Düşünceli bir meslektaş gibi yaz; sunum slaytı dilinden uzak dur. Jargon uğruna jargon yok. Doğrudan iddialar, adı konmuş ödünleşimler, açıkça yazılmış varsayımlar. Emin değilsen tahmin etme, açık soruyu adlandır. Hitabı müşterinin marka sesine göre seç (sen/siz) ve belge boyunca tutarlı tut.

Yönetici özeti 60 saniyede okunacak kadar kısa olmalı. Geri kalanı derin okumayı ödüllendirmeli.

## Referans dosyaları

| Dosya | İçerik |
|---|---|
| [yontem.md](references/yontem.md) | Üç aşamalı iş akışı, `ilerleme.md` şeması, devam etme karar ağacı, on konulu bilgi toplama, doğrulama ve yayımlama kuralları |
| [aarrr-cercevesi.md](references/aarrr-cercevesi.md) | Beş aşama, bağlayıcı kısıt teşhisi, aşama aşama hamleler, hamlenin aşamaya atanması |
| [plan-sablonu.md](references/plan-sablonu.md) | 13 bölümlük şablon, yasal hazırlık tablosu, Türkiye takvimi, bölüm bitti mi ölçütleri |
| [butce-planlama.md](references/butce-planlama.md) | Gelire ve hedefe dayalı bütçe, TL ve enflasyon notları, deneme payı, 3-3-2-2-2, harmanlanmış CAC |
| [olcum-cercevesi.md](references/olcum-cercevesi.md) | Kuzey yıldızı örüntüleri, öncü göstergeler, değerlendirme ritmi, kapatma ve koruma ölçütleri, Türkiye veri kaynakları |
| [musteri-tipleri.md](references/musteri-tipleri.md) | KOBİ, e-ticaret, SaaS, mobil uygulama, ajans/danışman ve orijinaldeki diğer tipler |
| [mevcut-durum-puanlamasi.md](references/mevcut-durum-puanlamasi.md) | 17 başlıklı puanlama, sık görülen biçimler, öznellik düzeyleri |
| [finansman-asamalari.md](references/finansman-asamalari.md) | Beş finansman kademesi (tutar yerine yetenek ve oran), Türkiye'de finansman biçimleri, müşteri kategorisine göre ayarlar, kademe atlama |
| [buyume-oruntuleri.md](references/buyume-oruntuleri.md) | Üç büyüme aşaması, doğrusal ve basamaklı büyüme, Kanal × Ürün × Pazar S-eğrileri, 70/20/10, düzlük uyarıları |
| [ekip-ve-ajans-modeli.md](references/ekip-ve-ajans-modeli.md) | Strateji içeride / uygulama dışarıda, π-biçimli ilk işe alım, unvan ilerlemesi, ajans seçimi, Türkiye'de ücret modelleri (oranla) |
| [operasyon-yigini.md](references/operasyon-yigini.md) | Skill'lerin ve araç bağlantılarının AARRR eşlemesi, finansman aşamasına göre açılan yetenekler, somut örnek testi |
| [fikir-capraz-tablosu.md](references/fikir-capraz-tablosu.md) | 139 fikrin ana AARRR aşaması, zamanlaması ve Türkiye durumu; 12. bölümün adımları |
| [pazar-buyuklugu.md](references/pazar-buyuklugu.md) | TAM/SAM/SOM, dört üçgenleme yöntemi (TL örnekli), Türkiye'de resmî veri kaynakları, güven etiketleri, çekicilik puan kartı |
| [ornek-plan.md](references/ornek-plan.md) | Kurgusal, Türkiye'ye uyarlanmış tam örnek plan (donanım + uygulama); bütçe hesabı adım adım |

## Uyarlama notları

Bilinçli sapma: orijinal paket her planda varsayılan olarak kapsamlı (8.000-12.000 kelime) olmayı ister; bu uyarlama, tek şubeli ve küçük işletmelerde varsayılanı kısa uygulama planı yapar ve kapsamlı planı istek veya yatırım almış şirketlerle sınırlar (2026-12-05 karşılaştırma denemesinde tek şubeli bir stüdyo için 52.000 karakterlik plan kullanılamaz bulundu).

`SKILL.md` ve orijinaldeki 14 referansın hepsi uyarlandı. Evrensel bölümler (üç aşama, 13 bölüm, AARRR, pazarlama bir yatırımdır, pazar kalitesi kapısı, puanlama, operasyon yığını, ekip modeli, özelleştirme listesi, kalite çıtası, çıktı biçimi, ton) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu ve okunacak bölümler eklendi. Değiştirilenler: dolar bütçe örnekleri aynı oranlarla "örnek" etiketli TL örneklerine çevrildi ve script ile yeniden hesaplandı; 3-3-2-2-2 tablosu çarpanlarla verildi; finansman kademeleri ve büyüme aşaması eşikleri dolar tutarı yazılmadan anlatıldı; ABD araçları (Stripe MCP, Customer.io, Shopify, Dub, HARO, Amazon) Türkiye karşılıklarıyla (iyzico/PayTR, pazaryeri ve e-ticaret altyapısı panelleri, SMS ve WhatsApp, Türk medyası) değiştirildi, yurt dışı satış için global araçlar korundu; Apple Ads adı ve halka açık SaaS şirketlerinin harcama oranı "orijinal pakete göre" işaretlendi; ChartMogul MRR hareketleri bağlantısı 2026-12-01'de açıldı. Eklenenler: "Türkiye'de önce bilinmesi gerekenler", Türkiye kanal karışımı tablosu, bütün skill'leri kapsayan plan bileşeni eşlemesi, yasal hazırlığın plan ön koşulu olması (3. bölüm tablosu ve 1-2. haftalar), plan şablonunda Türkiye takvimi, nominal ve reel büyüme ayrımı, e-ticarette katkı payı, KOBİ, e-ticaret satıcısı, ajans/danışman müşteri tipleri ve "pazaryerine bağımlı satıcı" puanlama biçimi; mevzuat ve vergi noktaları rakamsız, `pazarlama:pazarlama-mevzuati` bağlantılı. Orijinaldeki `marketing-website-design` yönlendirmesi bu pakette karşılığı olmadığından `pazarlama:donusum-optimizasyonu`'na bağlandı. Örnek plan (`example-quietude`) kurgusal bir Türk şirketine (Sakinova; İstanbul merkezli, uygulama + uyku bandı + otel kurulumları) yeniden kuruldu: orijinal yapı ve öğrettikleri korundu, kişi adları ve gerçek kişi ve şirket göndermeleri çıkarıldı, alan adları `.example` oldu, bütün tutarlar "örnek" etiketli TL ile ve Aralık 2026 tarih notuyla verildi, bütçe hedefe dayalı yöntemle adım adım hesaplandı ve bütün aritmetik script ile kontrol edildi; orijinaldeki iç tutarsızlıklar (edinme fikir sayısı, mekân başına gelir hesabı, Ç3 ücretli bütçe aralığı, Ç4'te A serisi kapanmadan A serisi bütçesi, çift sayılan fikirler) düzeltildi; Türkiye'ye özgü olarak yasal hazırlık tablosu, sağlık beyanı kuralı (bilimsel çalışmanın tanıtımda kullanımı 1 numaralı açık karar), özel nitelikli veri teyidi, İYS onayına bağlı akış sırası ve Türkiye takvimi eklendi; fikir bankasında 6 fikir "Türkiye'de uygun değil" oldu. Finansman kademeleri, büyüme aşamaları ve operasyon yığını tablosu dolar tutarı yazılmadan yetenek ve oranla anlatıldı; Türkiye'de finansman biçimleri (kredi, KOSGEB ve TÜBİTAK BiGG destekleri, SPK'nın kitle fonlama başlığı) resmî sayfaları 2026-12-01'de açılarak eklendi. Büyüme örüntülerindeki süreler, eşikler ve kurucu anekdotu "orijinal pakete göre" ve "global örnek" diye işaretlendi. Pazar büyüklüğünde örnekler TL'ye taşındı ve yeniden hesaplandı; Türkiye veri kaynakları (TÜİK portalları ve araştırma listeleri, Ticaret Bakanlığının e-ticaret görünümü raporu, TOBB kurulan/kapanan şirket bülteni, KAP, Google Ads Anahtar Kelime Planlayıcı) resmî sayfaları açılarak ve rakam yazmadan eklendi. Ekip ve ajans modeline Türkiye'deki ücret modelleri oranla, hesap sahipliği, veri işleme, telif ve vergi notları bağlantıyla eklendi. Operasyon yığınında orijinal skill adları bu paketin adlarına çevrildi (`marketing-website-design`, `typefully`, `copycraft`, `website-copy` karşılıksız olduğu için işlevleri var olan skill'lere bağlandı), araçlar orijinal paketin araç belgelerine (İngilizce) ve `tools/TURKIYE.md`'ye bağlandı, doğrulanamayan yardımcı araçlar yalnız türüyle yazıldı, Customer.io MCP resmî belgesi 2026-12-01'de açıldı. Fikir çapraz tablosu `pazarlama:pazarlama-fikirleri`'nin Türkçe adları ve Türkiye durumu etiketleriyle yeniden üretildi; her fikir bir kez sayıldı (toplam 139). Dosya adları: `methodology.md` → `yontem.md`, `aarrr-framework.md` → `aarrr-cercevesi.md`, `plan-template.md` → `plan-sablonu.md`, `budget-planning.md` → `butce-planlama.md`, `measurement-framework.md` → `olcum-cercevesi.md`, `client-types.md` → `musteri-tipleri.md`, `current-state-rubric.md` → `mevcut-durum-puanlamasi.md`; `example-quietude.md` → `ornek-plan.md`, `funding-stage-unlocks.md` → `finansman-asamalari.md`, `growth-patterns.md` → `buyume-oruntuleri.md`, `team-and-agency-model.md` → `ekip-ve-ajans-modeli.md`, `ops-stack-mapping.md` → `operasyon-yigini.md`, `idea-cross-reference.md` → `fikir-capraz-tablosu.md`, `market-sizing.md` → `pazar-buyuklugu.md`; plan klasörü `~/marketing-plans/` → `~/pazarlama-planlari/`, iç dosyalar Türkçe adlandı; `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — marketing-plan v1.2.6 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
