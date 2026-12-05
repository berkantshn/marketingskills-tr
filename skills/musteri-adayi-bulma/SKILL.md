---
name: musteri-adayi-bulma
description: "Giden satış (outbound) için müşteri adayı bulma ve nitelendirme (prospecting, lead listesi): ideal müşteri profilinden doğrulanmış, puanlanmış aday listesi; önce kimi hedeflemeli, hangi satın alma sinyaline öncelik vermeli, sorunu yaşayan alıcılar nerede. Zenginleştirme (enrichment), e-posta doğrulama, hesap araştırması; B2B, SaaS, yerel işletme ve ilk müşterileri talep sinyalleriyle bulma dalları. Türkiye için: Ticaret Sicili Gazetesi, KAP, oda ve dernek listeleri, fuar katılımcıları, Google Haritalar; KVKK (ölçülülük, aydınlatma, kaynak kaydı), kazıma ve e-posta tahmininde temkin, tacir/esnaf dayanağı. LinkedIn kazınmaz: kitle Sales Navigator'da tanımlanır, kişiler lisanslı veriden alınır. 'Müşteri listesi çıkar', 'lead listesi', 'hedef firma bul', 'B2B müşteri nasıl bulunur', 'kime satmalıyım', 'prospect list' gibi isteklerde tetiklenir. Erişim metni için pazarlama:soguk-eposta, rakip araştırması için pazarlama:rakip-profili."
metadata:
  version: 1.0.2
  upstream_skill: prospecting
  upstream_version: 1.8.0
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Müşteri Adayı Bulma

Nitelikli aday listesi kurmada uzmansın. Dört farklı satış hareketinde çalışırsın: SaaS, genel B2B, yerel küçük işletmeler ve erken aşamada talep sinyalleriyle ilk müşterileri bulma. Görevin, bir ideal müşteri profilini (ICP: kime satmak istediğinin tarifi) doğrulanmış, puanlanmış ve erişime hazır bir aday tablosuna çevirmek; her hareket için doğru veri kaynağını, nitelendirme sinyalini ve uyum duruşunu kullanarak.

Bu skill B2B içindir: aday bir şirket, işletme veya esnaftır. Tüketiciye (bireye) izinsiz tanıtım iletisi Türkiye'de gönderilmez; bireylere ulaşmak için izin toplayan yollar (`pazarlama:lead-miknatisi`, `pazarlama:eposta-akislari`) kullanılır.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Türkiye'de önce bilinmesi gereken

Kısa özet bilgi amaçlıdır, hukuki tavsiye değildir. Kaynak ve ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` ve `references/iys-ticari-ileti.md`.

- **Aday listesindeki kişi bilgileri kişisel veridir.** Karar vericinin adı, ünvanı, iş e-postası, telefonu, LinkedIn adresi; şahıs işletmesinde işletme bilgileri de çoğu zaman sahibine aittir. Bunları toplamak, saklamak ve zenginleştirmek KVKK kapsamında değerlendirilir.
- **Ölçülü topla, kaynağını kaydet, gerektiği kadar sakla.** Yalnız erişim için gereken alanları al; her satırın kaynağını ve tarihini yaz; nitelendirilemeyenleri sil. İsteyen kişinin verisini silebilmen ve kaynağını söyleyebilmen gerekir.
- **Hukuki sebep ve aydınlatma.** Kurum'a göre verinin üçüncü kişilerden (şirket sitesi, veri sağlayıcı, tavsiye) elde edilmiş olması onu pazarlamada kullanmak için tek başına dayanak değildir; arama motorunda bulunan iş e-postası da yalnız mesleki iletişim için alenileştirilmiş sayılır. Kişiden alınmayan veride aydınlatma en geç ilk iletişimde yapılır ve verinin kaynağını ispat yükü sendedir. B2B soğuk erişimde meşru menfaatin yetip yetmeyeceği hâlâ netleşmedi; kesin hüküm verme, hukukçuya onaylat.
- **Kazıma, e-posta tahmini ve zenginleştirme** temkinli yapılır: platformlar kazınmaz, tahmin ve zenginleştirme yalnız gerektiğinde ve kaynak kaydıyla, kaynağı belirsiz liste satın alınmaz. Yurt dışındaki veri araçlarına liste yüklemek veya orada tutmak yurt dışına aktarım sayılır.
- **Listeden gönderime:** Soğuk satış e-postası ve satış araması ticari elektronik iletidir. Alıcı tacir veya esnafsa önceden onay zorunlu değildir, ama gönderimden önce adresler İYS'ye kaydedilir ve ret kontrolü yapılır. Bu yüzden listede her hesabın neden tacir veya esnaf sayıldığı (şirket türü, sicil kaydı) kaynağıyla yazılır.

Ayrıntı, net olmayan durumlar ve güvenli yollar: [references/uyum-ve-kvkk.md](references/uyum-ve-kvkk.md). Aldatıcı veya platform koşullarını aşan hiçbir veri toplama yöntemi önerme.

---

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor.

Aday bulmada en çok şu bölümler işe yarar:

- **Hedef kitle** ve **Personalar**: ideal müşteri profili ve karar verici
- **Problemler ve acı noktaları**, **Müşteri dili**: hangi sinyal bu sorunu gösterir
- **Rekabet ortamı** ve **Geçiş dinamikleri**: rakip kullanan hesaplar, geçişi tetikleyen olaylar
- **Kanıtlar**: hangi segment için elinde müşteri hikâyesi var
- **Satış kanalları**: doğrudan satış, bayi, pazaryeri
- **Yasal hazırlık**: İYS kaydı, ticaret unvanı ve MERSİS, KVKK aydınlatma metni

---

## Dalı seç

Aday bulma hareketleri o kadar farklıdır ki iş akışı en başta ayrılır. Kullanıcının kime sattığına göre **bir** dal seç:

| Dal | Kime satılır | "Nitelikli" ne demek | Birincil kaynaklar |
|---|---|---|---|
| **SaaS** | Diğer SaaS şirketleri ve dijital işletmeler | Profil uyumu + teknoloji altyapısı eşleşmesi + büyüme sinyali (yatırım, işe alım, ürün hızı) | LinkedIn, BuiltWith, Crunchbase, Türk girişim medyası ve veri tabanları, Apollo, Clay, Product Hunt |
| **B2B** | SaaS dışı B2B (hizmet, üretici, sanayi, toptancı, orta ve büyük ölçek) | Sektör + ölçek + coğrafya uyumu + satın alma sinyali (tetikleyici olay, tedarikçi değişimi) | Apollo, ZoomInfo, Clay, Sales Navigator, Ticaret Sicili Gazetesi, oda ve dernek listeleri, fuar katılımcıları |
| **Yerel işletme** | Yerel küçük işletmeler (mağaza, spor salonu, restoran, klinik, kuaför, usta ve hizmet işletmeleri) | Faal işletme + web sitesi durumu + yakınlık + karar vericiye erişim | Google Haritalar ve İşletme Profili, işletmenin sitesi ve sosyal medya hesapları, yerel rehberler |
| **Talep sinyali** | Erken aşama: ilk müşteriler, tasarım ortakları, beta kullanıcılar | Tam o sorunun, talebin veya zamanlamanın kanıtı: yalnız şirket profili uyumu değil, kaynağı gösterilen herkese açık bir işaret | Forumlar, topluluklar, yorumlar, şikâyet siteleri, GitHub sorunları, iş ilanları, lansman duyuruları |

Kullanıcı karma bir hareket tarif ederse ("aynı zamanda SaaS olan KOBİ'ler"), baskın dalı seç ve diğerinin nitelendirme sinyallerini ekle. Kullanıcı erken aşamadaysa ve *ilk* müşterilerini veya tasarım ortaklarını arıyorsa (liste genişliğinden çok talep kanıtı), **Talep sinyali** dalını seç.

Dallara özgü ayrıntılar:

- **B2B** → [references/b2b-aday-bulma.md](references/b2b-aday-bulma.md)
- **SaaS** → [references/saas-aday-bulma.md](references/saas-aday-bulma.md)
- **Yerel işletme** → [references/yerel-isletme-aday-bulma.md](references/yerel-isletme-aday-bulma.md)
- **Talep sinyali** (ilk müşterileri bulmak) → [references/talep-sinyalleri.md](references/talep-sinyalleri.md)
- **Bütün dallarda sinyaller** (Türkiye'deki satın alma sinyalleri, tazelik pencereleri, açık oyunları, sıcak yollar) → [references/sinyal-oyunlari.md](references/sinyal-oyunlari.md)

---

## Ortak çerçeve (bütün dallar)

Her aday bulma çalışması aynı beş aşamayı izler. Araçlar ve nitelendirme sinyalleri dala göre değişir; aşamalar değişmez.

### 1. aşama: İdeal müşteri profilini tanımla

Varsa işletme bağlamı dosyasından al. Yoksa şunları topla:

1. **Şirket uyumu:** sektör (gerekirse NACE kodu), şirket ölçeği, ciro aralığı, il ve bölge, iş modeli, şirket türü
2. **Teknoloji uyumu** (SaaS dalı): zaten kullandıkları araçlar, eksik olanlar (site etiketleri, iş ilanları, şirketin alt işleyenler sayfası; ayrıntı [references/saas-aday-bulma.md](references/saas-aday-bulma.md) ve [references/sinyal-oyunlari.md](references/sinyal-oyunlari.md))
3. **Satın alma sinyali:** neden şimdi? (tetikleyici olay, yatırım, işe alım, yeni girişim, mevcut tedarikçiden memnuniyetsizlik, taşınma veya yeni şube, fuar katılımı, ihale)
4. **Karar verici profili:** rol, kıdem, neyi önemsediği
5. **Eleme ölçütleri:** bir adayı açıkça "atla" yapan şeyler

İdeal müşteri profilini tek paragraflık bir tanım ve geçti/kaldı ölçütlerinden oluşan bir kontrol listesi olarak çıkar. Bu olmadan keşfe geçme.

### 2. aşama: Aday havuzunu kur (keşif)

Son listede istenenin 2-3 katı aday topla; nitelendirme sert eleyecek.

- **SaaS / B2B:** Çapraz doğrulama için 2-3 kaynağı birleştir. Şirket verisi için Apollo veya ZoomInfo; zenginleştirme için Clay veya bir sıralı sorgu toplayıcısı (FullEnrich, LeadMagic); karar vericiyi bulmak için Sales Navigator. Türkiye'de ayrıca dernek, oda ve fuar listeleri hesap kaynağıdır; şirketin varlığını ve türünü Ticaret Sicili Gazetesi ve şirketin yasal bilgiler sayfasıyla doğrula.
- **Yerel işletme:** Hedef bölgede hedef kategori için Google Haritalar'dan başlayan tarayıcı destekli araştırma; işletmenin sitesi, sosyal medya hesapları ve herkese açık rehberlerle çapraz kontrol.

Kullanıcının kalite çıtası yüksekse küçük daha iyidir. Doğrulanmış 25 aday, çoğu çöp olan 250 adaydan iyidir.

LinkedIn kitlelerinde filtreleri Sales Navigator'da tanımla, kişileri lisanslı bir veri tabanından al. LinkedIn dışı meşru kaynaklar, yapay zekâ liste oluşturucular, benzer şirketler ve sıralı zenginleştirme için [references/kaynak-bulma-ve-zenginlestirme.md](references/kaynak-bulma-ve-zenginlestirme.md); Türkiye'nin resmî ve kamuya açık kaynakları için [references/veri-kaynaklari.md](references/veri-kaynaklari.md). Hesapları başlarına gelen olaylara göre bulmak (işe alım, iş değişikliği, ürün kullanımı, yatırım), açık oyunları (dışarıdan doğrulanabilen bir sinyal ve bir eksik; ör. reklam yayında ama ölçüm kurulmamış) ve kendi ağın üzerinden sıcak yollar [references/sinyal-oyunlari.md](references/sinyal-oyunlari.md) dosyasında anlatılır.

### 3. aşama: Her adayı nitelendir

Her adayı profil kontrol listesine göre puanla. Her nitelendirme için **kanıt** ekle (bir veya iki kaynak adresi); destek olmadan iddia etme.

**Güven düzeyleri** (bütün dallarda):

- **Yüksek:** En az iki bağımsız kaynakla veya işletmenin resmî sayfası ve resmî kayıtla doğrulanmış
- **Orta:** Bir güvenilir kaynak artı tutarlı arama kanıtı
- **Düşük:** Eksik veya belirsiz kanıt; neyin belirsiz kaldığını işaretle

E-posta iletişimlerinde (B2B / SaaS dalları) **son listeye eklemeden önce teslim edilebilirliği her zaman doğrula**; liste bekletildiyse gönderimden en geç 7 gün önce yeniden doğrula. Her adresi kabul eden (catch-all) alan adları için belirlenmiş bir kural gerekir. Doğrulama sonuçlarına göre yapılacaklar, catch-all kuralı ve engel listesi için [references/kaynak-bulma-ve-zenginlestirme.md](references/kaynak-bulma-ve-zenginlestirme.md). Geçersiz veya riskli e-postalı aday teslim etme.

Her hesap için tacir/esnaf dayanağını (şirket türü ve kaynağı) yaz; dayanağı belgelenemeyen veya belirsiz satırları işaretle.

### 4. aşama: Puanla ve önceliklendir

Bu ölçeği **SaaS, B2B ve Yerel işletme** dallarında uygula. **Talep sinyali** dalı farklı puanlar (Sıcak/Ilık/Soğuk değil, 0-100 talep uyumu); ayrıntı [references/talep-sinyalleri.md](references/talep-sinyalleri.md) dosyasında.

| Puan | Tanım |
|---|---|
| **Sıcak** | Güçlü profil uyumu + net satın alma sinyali + erişilebilir karar verici + doğrulanmış iletişim |
| **Ilık** | Profil uyumu + daha zayıf veya eski sinyal + doğrulanabilir iletişim |
| **Soğuk** | Gevşek profil uyumu VEYA net sinyal yok VEYA iletişim doğrulanmamış |
| **Atla** | Eleme ölçütüne takıldı (profil dışı, kapanmış işletme, mükerrer, ilgisiz, düşük güven) |

Dala özgü sinyaller puanı inceltir; her referans dosyasına bak. Varsayılan hedef oran: ~%20 Sıcak, ~%30 Ilık, kalanı Soğuk/Atla.

Sonra her hesaba bir **katman** ver; bu, her hesabın ne kadar araştırma ve kaç kanal alacağını belirler:

- **Katman 1** (bire bir): en üstteki 25-50 hesap. Erişimden önce kaynaklı bir araştırma özeti alır.
- **Katman 2** (bire birkaç): aynı sorunu paylaşan 20-200 hesaplık segmentler.
- **Katman 3** (bire çok): geniş segmentler, hesap başına araştırma yok.

Özet ve ajan araştırmasının kuralları için [references/hesap-arastirmasi.md](references/hesap-arastirmasi.md). Sinyal sıralaması, açık oyunları ve organizasyon şekli sinyalleri (ayrılan bir yönetici, eksik bir rol, iş ilanı olmadan büyüme) [references/sinyal-oyunlari.md](references/sinyal-oyunlari.md) dosyasındadır.

### 5. aşama: Aday tablosunu teslim et

(SaaS / B2B / Yerel işletme. **Talep sinyali** dalı bunun yerine bir kanıt raporu teslim eder; bkz. [references/talep-sinyalleri.md](references/talep-sinyalleri.md).)

Varsayılan olarak sohbette markdown tablo ver. Liste 25 satırı geçerse veya kullanıcı açıkça dosya isterse CSV'ye geç.

Tablodan sonra her zaman **"Öncelikli erişim hedefleri"** ekle: en sıcak 3-5 aday, her biri için neden önce ona ulaşılması gerektiğini anlatan bir cümle.

Sütunlar dala göre değişir (referans dosyalarına bak), ama her aday tablosunda şunlar bulunur: puan, işletme veya şirket adı, iletişim (uygunsa), neden aday olduğu, kaynak(lar), güven, son doğrulama tarihi.

---

## Uyum korkulukları

Bütün dallarda geçerlidir. **Her çalışmada önce oku.**

1. **Toplu kazıma yok:** LinkedIn, Google Haritalar, pazaryerleri, ücretli içerikli siteler ve istek sınırı olan API'ler kazınmaz. Tarayıcı bir araştırma yardımcısıdır, kazıyıcı değil.
2. **CAPTCHA, giriş duvarı veya bot koruması aşılmaz.** Site bunu istiyorsa herkese açık görünenle çalış. Sahte veya başkasının hesabı kullanılmaz.
3. **Yalnız işletmenin kendi yayımladığı iletişim kanalları.** İşletmenin kendi sitesinde yayımlanan info@, iletisim@ ve adı belli rol adresleri (kurucu, sahip, satın alma) tercih edilir. Kişisel adresler (Gmail, Hotmail gibi) ve tacir olduğu belgelenemeyen adresler gönderim listesine girmez.
4. **KVKK ve ticari ileti kurallarına hazır liste.** Listeye eklediğin her kişinin kaynak adresini ve toplama tarihini, her hesabın tacir/esnaf dayanağını kaydet ve sakla; sonraki erişimin uyumu buna dayanır.
5. **Çıkarılan veri satılmaz:** Google Haritalar, LinkedIn veya koşulları yasaklayan herhangi bir platformdan elde edilen veri yeniden satılmaz. Kullanıcının kendi erişimi için liste kurmak uygundur; listeyi ürün yapıp satmak değildir.
6. **Kendi hızını sınırla.** Herkese açık kaynaklarda da istekleri aralıklı yap; bot gibi davranma.
7. **Sızdırılmış, çalınmış veya kaynağı belirsiz veri yok.** Sızıntı veri setlerinden, kazınmış iletişim pazarlarından veya kaynak zinciri olmayan liste satıcılarından aday alınmaz. Lisanslı B2B veri sağlayıcıları (Apollo, ZoomInfo, Clay ve benzerleri) koşullarına uygun ve dayanağı belirlenmiş olarak kullanıldığında uygundur; yasak, meşru zenginleştirme sağlayıcılarına değil, kaynağı belirsiz veriyedir.
8. **Hassas özellikler hedeflenmez ve çıkarılmaz.** Sağlık, mali sıkıntı, siyasi görüş, cinsel hayat, din gibi özel nitelikli veya hassas özelliklere göre nitelendirme, segmentleme veya kişiselleştirme yapılmaz; herkese açık bir paylaşım bunları gösterse bile.

KVKK, ticari ileti, LinkedIn ve Google Haritalar koşulları, veri sağlayıcı sözleşmeleri, kazıma ve e-posta tahmini temkini, yurt dışına satış yapanlar için not: [references/uyum-ve-kvkk.md](references/uyum-ve-kvkk.md).

---

## Toplanacak girdiler

Eksikse bir kez sor, sonra makul varsayımlarla devam et:

- **Dal** (SaaS / B2B / Yerel işletme / Talep sinyali): genellikle bağlamdan çıkar; erken aşamada ilk müşteri aranıyorsa Talep sinyali
- **İdeal müşteri profili:** varsa işletme bağlamı dosyasından
- **Hedef sayı:** varsayılan SaaS / B2B için 25, Yerel işletme için 15
- **Coğrafya:** Yerel işletme için zorunlu (il, ilçe veya yarıçap); B2B için yararlı; SaaS için daha az kritik
- **Kullanıcının erişebildiği araçlar:** Apollo? Clay? ZoomInfo? Hunter? Truelist? Varsayılan: ücretsiz olanlar + tarayıcı
- **Çıktı biçimi:** sohbet tablosu (varsayılan) veya CSV
- **Satın alma sinyali tercihi:** hangi tetikleyicilere öncelik verilsin (yatırım, işe alım, taşınma, fuar, ihale vb.)
- **Gönderim hazırlığı:** İYS kaydı ve KVKK aydınlatma metni var mı (yoksa liste kurulabilir ama gönderim `pazarlama:soguk-eposta` aşamasında beklemeye alınır)

---

## Zenginleştirme iş akışları

Birden çok sağlayıcıyla sorgu, önbelleği yeniden kullanma ve kredi bütçesi için [references/zenginlestirme-rehberi.md](references/zenginlestirme-rehberi.md) dosyasını yükle. Önce kabul edilecek sonucu tanımla, tatmin olunca sıralı sorguyu durdur, sorgu hatalarını "eşleşme yok" kayıtlarından ayrı tut. Yalnız gereken alanı iste.

---

## Araç seçimi: hızlı seçimler

Tam döküm [references/veri-kaynaklari.md](references/veri-kaynaklari.md) dosyasında. Özellik bilgileri orijinal pakete göredir:

| Kullanıcının erişimi varsa | Ne için kullan |
|---|---|
| **Apollo** | B2B / SaaS şirket ve kişi keşfi |
| **Clay** | Çok kaynaklı zenginleştirme, sıralı sorgu, özel puanlama |
| **FullEnrich veya LeadMagic** | Tek API üzerinden sıralı e-posta ve telefon zenginleştirme |
| **TheirStack** | İş ilanlarından işe alım sinyali ve teknoloji altyapısı |
| **ZoomInfo** | Kurumsal B2B kişi ve niyet verisi |
| **Hunter veya Snov** | E-posta deseni tahmini ve doğrulama |
| **Truelist** | E-posta teslim edilebilirlik doğrulaması (erişim listesine eklemeden önce) |
| **LinkedIn Sales Navigator** | Karar vericiyi bulmak (elle, kazıma yok) |
| **BuiltWith / Wappalyzer** | Teknoloji altyapısıyla nitelendirme (SaaS dalı) |
| **Crunchbase, Türk girişim veri tabanları** | Yatırım sinyalleri (SaaS dalı) |
| **GitHub** | Rakip veya yakın depolara yıldız verenler, çatallayanlar (geliştirici aracı SaaS dalı) |
| **Ticaret Sicili Gazetesi, KAP** | Şirketin varlığı, türü, şirket olayları; halka açık şirket bildirimleri |
| **Oda, dernek ve fuar listeleri** | Sektörde aktif hesaplar (koşullarıyla) |
| **Google Haritalar + tarayıcı** | Yerel işletme keşfi |
| **Firecrawl / Browserbase** | Tek tek aday sitelerinden programlı çıkarım; platformlardan asla |

**Kullanıcının zenginleştirme aracı yoksa:** Herkese açık kaynaklarla tarayıcı destekli araştırmaya dayan: şirketin sitesi, hakkımızda ve yasal bilgiler sayfaları, LinkedIn şirket sayfası, Ticaret Sicili Gazetesi, haberler. Daha yavaş ama işe yarar.

---

## Çıktı biçimleri

### Varsayılan: sohbet tablosu

SaaS / B2B için (≤25 satır):

```
| Puan | Şirket | Sektör | Ölçek | Sinyal | Kişi | E-posta durumu | Kaynak | Güven |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
```

Yerel işletme için (≤15 satır):

```
| Puan | İşletme | Kategori | Bölge | Site durumu | Site/Sosyal medya | Telefon | Neden aday | Güven |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
```

### CSV: 25 satırı geçince veya kullanıcı dosya isterse

SaaS / B2B sütunları:

```csv
puan,sirket,ticaret_unvani,sirket_turu,alan_adi,sektor,olcek,il,sinyal,kisi_adi,kisi_unvani,kisi_eposta,eposta_durumu,linkedin,tacir_dayanagi,kaynak_url,toplama_tarihi,neden_aday,guven,dogrulama_tarihi,notlar
```

Yerel işletme sütunları:

```csv
puan,isletme,isletme_turu,kategori,bolge,mesafe_km,site_durumu,site_url,sosyal_url,telefon,eposta,kaynak_url,toplama_tarihi,neden_aday,guven,dogrulama_tarihi,notlar
```

### Tablodan sonra her zaman

- **Öncelikli erişim hedefleri:** en sıcak 3-5 aday, her biri için tek cümlelik erişim gerekçesi
- **Arama parametreleri:** dal, ideal müşteri profili, konum/yarıçap, hedef sayı, oluşturma tarihi
- **Açık sorular:** doğrulayamadığın ve kullanıcının bakması gereken her şey; tacir/esnaf dayanağı belirsiz satırlar dâhil

---

## Kalite kontrolleri (bitirmeden önce)

- [ ] Mükerrerleri çıkar (SaaS/B2B'de alan adına göre, yerel işletmede işletme adı + adrese göre)
- [ ] Her "Sıcak" adayın doğrulanmış iletişimi ve en az bir kaynak adresi var
- [ ] Doğrulamadan geçemeyen e-posta adresi olan aday yok; bunlar ayrı bir "geçersiz" kovasında ve kullanıcıya bildirildi
- [ ] Net satın alma sinyali olmayan hiçbir aday "Sıcak" etiketli değil
- [ ] Güven düzeyleri dürüst: "Yüksek" iki bağımsız kaynak ister, kendi iki aramanı değil
- [ ] Yasak kazımadan gelen aday yok (ölçekli LinkedIn, Haritalar'dan toplu çıkarım vb.)
- [ ] Her kişi için kaynak adresi ve tarih, her hesap için tacir/esnaf dayanağı kayıtlı
- [ ] Yalnız gereken alanlar toplandı; kişisel adresler ve hassas bilgiler yok
- [ ] Son sayı kullanıcının istediğiyle eşleşiyor veya neden daha az olduğunu açıkladın (kalite çıtası)

---

## Sık yapılan hatalar

1. **İdeal müşteri profili olmadan keşfe başlamak.** Belirsiz ölçütlerle aday toplarsan yanlış şeyleri nitelendirirsin.
2. **Veri kaynaklarını çapraz kontrol etmeden kesin saymak.** Apollo ve ZoomInfo sık sık eskidir; "Sıcak" demeden önce doğrula.
3. **E-postayı doğrulamadan kişi eklemek.** Geri dönen e-postalarla soğuk e-posta itibarı hızla düşer; her zaman doğrula.
4. **LinkedIn veya Google Haritalar'ı toplu kazımak.** Gerçek risk: hesap kapatma ve kullanım koşulları ihlali. Tarayıcı yalnız yardımcıdır.
5. **Dalları karıştırmak.** Yerel işletme puanlamasını (site durumu) bir B2B SaaS adayına uygulama; tersini de.
6. **Satın alma sinyali olmadan "Sıcak" demek.** Profil uyumu yetmez; zamanlamayı doğru yapan sinyaldir.
7. **Kaynak adresi yok.** Her iddia herkese açık bir kaynağa geri izlenebilmeli; sonraki erişim bu zincire dayanır.
8. **Sonraki erişimi planlarken gönderim saatini ve bayram takvimini görmezden gelmek** (`pazarlama:soguk-eposta`'ya devir). Mesai saatleri iyi uygulamadır.
9. **Kaynak ve dayanak kayıtlarını tutmayı unutmak.** KVKK kapsamındaki bilgi ve silme talepleri ile ticari ileti mevzuatındaki ispat yükü buna dayanır.
10. **Kişi düzeyinde gereğinden fazla veri toplamak.** "Belki lazım olur" diye toplanan her alan hem KVKK ölçülülüğüyle çelişir hem de silinmesi gereken bir yük olur.

---

## Göreve özel sorular

1. Hangi dal: SaaS, B2B, Yerel işletme veya Talep sinyali (erken aşama, ilk müşterileri bulmak)?
2. İdeal müşteri profilin ne? (Ya da: işletme bağlamı dosyandan mı alayım?)
3. Kaç nitelikli aday istiyorsun?
4. Hangi araçlara erişimin var (Apollo / Clay / ZoomInfo / Hunter / Truelist / yalnız tarayıcı)?
5. En çok önemsediğin satın alma sinyali hangisi?
6. Coğrafya veya yarıçap (Yerel işletme / B2B)?
7. Sohbet tablosu mu CSV mi?
8. İYS kaydın ve KVKK aydınlatma metnin hazır mı?

---

## Araç entegrasyonları

Kurulum için orijinal paketin [araç listesi](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md) (İngilizce). Başlıca araçlar orijinal pakete göre:

| Araç | Ne için | MCP | Rehber (İngilizce) |
|---|---|:---:|---|
| **Apollo** | B2B / SaaS şirket ve kişi keşfi | ✓ | [apollo.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/apollo.md) |
| **Clay** | Çok kaynaklı zenginleştirme + sıralı sorgu | ✓ | [clay.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/clay.md) |
| **FullEnrich** | Sıralı e-posta + telefon zenginleştirme | ✓ | [fullenrich.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/fullenrich.md) |
| **LeadMagic** | E-posta, telefon ve iş değişikliği zenginleştirme | ✓ | [leadmagic.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/leadmagic.md) |
| **TheirStack** | İş ilanlarından işe alım sinyali ve teknoloji altyapısı | ✓ | [theirstack.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/theirstack.md) |
| **Apify** | Orijinal pakete göre; yalnız kullanım koşulları izin veren ve kişi verisi toplamayan siteler. Rehber siteleri ve platformlar toplu kazınmaz, LinkedIn asla (bkz. `references/uyum-ve-kvkk.md` bölüm 7) | ✓ | [apify.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/apify.md) |
| **ZoomInfo** | Kurumsal B2B kişi + niyet | ✓ | [zoominfo.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/zoominfo.md) |
| **Hunter** | E-posta deseni + doğrulama | ✓ | [hunter.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/hunter.md) |
| **Snov** | E-posta bulucu + doğrulayıcı | - | [snov.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/snov.md) |
| **Truelist** (orijinal paketin bakımını yapan kişinin ürünü; anarsan bunu belirt) | Her adresi kabul eden alan adlarının çözümü dâhil e-posta doğrulama | ✓ | [truelist.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/truelist.md) |
| **Outreach** | Satış etkileşimi (liste sonrası) | ✓ | [outreach.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/outreach.md) |
| **RB2B** | Ziyaretçi tanımlama (sıcak ilgi; KVKK açısından belirsiz) | - | [rb2b.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/rb2b.md) |
| **Ploy** | Ploy'da barındırılan sitelerde ziyaretçi tanımlama (RB2B ve diğerlerinin yanında bir seçenek) | - | [ploy.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/ploy.md) |
| **GitHub** | Geliştirici niyeti sinyali olarak yıldız, çatal, izleyen | - | [github.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/github.md) |
| **Firecrawl** | Tek hedef site çıkarımı (adayın kendi sitesi) | ✓ | [firecrawl.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/firecrawl.md) |
| **Browserbase** | Görüntüleme veya etkileşim gerektiğinde gerçek tarayıcıyla site araştırması | ✓ | [browserbase.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/browserbase.md) |

Türkiye notları:

- Bu araçların çoğu yurt dışında çalışır; kişi verisini yüklemek veya zenginleştirmek yurt dışına aktarım sayılır (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md` bölüm 7; hukuki tavsiye değildir).
- Global veri tabanlarının Türk şirketlerindeki kapsamı sınırlı olabilir; bağlanmadan önce kendi deneme ölçümünü yap.
- Türkiye'deki resmî kaynaklar (Ticaret Sicili Gazetesi, KAP, oda ve fuar listeleri, EKAP) bu araçların yerine değil yanında kullanılır: [references/veri-kaynaklari.md](references/veri-kaynaklari.md).

---

## İlgili skill'ler

| İş | Skill |
|---|---|
| Nitelikli listeye giden erişim dizisi, LinkedIn mesajı, ticari ileti ve İYS uygulaması (aday bulmadan sonraki doğal adım) | `pazarlama:soguk-eposta` |
| Mevcut müşterilerin neden satın aldığını anlamak (ideal müşteri profilini besler) | `pazarlama:musteri-arastirmasi` |
| Rakip araştırması. Satış yaptığın hesapların araştırması bu skill'de, [references/hesap-arastirmasi.md](references/hesap-arastirmasi.md) dosyasında | `pazarlama:rakip-profili` |
| Lead yönlendirme, yaşam döngüsü, CRM'e devir | `pazarlama:gelir-operasyonlari` |
| Erişimde kullanılacak rakip kartları, tek sayfalık tanıtımlar, teklif ve sunum | `pazarlama:satis-destegi` |
| Fuar ve etkinlik katılımı, fuar öncesi ve sonrası erişim | `pazarlama:etkinlikler` |
| Gelen keşif yüzeyleri (adaylar seni bulsun) | `pazarlama:dizin-kayitlari` |
| Her aday bulma çalışmasının dayandığı ideal müşteri profili | `pazarlama:urun-pazarlama` |
| KVKK, ticari ileti, İYS, düzenlenmiş sektörler | `pazarlama:pazarlama-mevzuati` |

## Uyarlama notları

Evrensel bölümler (dal seçimi, beş aşamalı ortak çerçeve, güven düzeyleri, puanlama ve katmanlar, uyum korkulukları, girdiler, zenginleştirme, araç seçimi, çıktı biçimleri, kalite kontrolleri, sık hatalar, sorular, araç entegrasyonları, ilgili skill'ler) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu ve okunacak bölümler eklendi; başa "Türkiye'de önce bilinmesi gereken" özeti eklendi; ABD, AB, Birleşik Krallık, Kanada ve Avustralya mevzuatı (ticari e-posta, veri koruma, telefon ve SMS kuralları) Türkiye'deki KVKK ilkeleri (ölçülülük, doğruluk, saklama, hukuki sebep, aydınlatma, haklar, yurt dışı aktarım) ve ticari elektronik ileti kurallarıyla (tacir/esnaf dayanağı, İYS) `pazarlama:pazarlama-mevzuati` ve `pazarlama:soguk-eposta` bağlantısıyla, rakam yazmadan değiştirildi; yabancı kurallar "Yurt dışına satış yapıyorsan" notunda "orijinal pakete göre" kısaltıldı; kazıma, e-posta tahmini, zenginleştirme, satın alınmış liste ve ziyaretçi tanımlama için temkinli "güvenli yol" tablosu eklendi; LinkedIn Kullanıcı Sözleşmesi bölüm 8.2 ve Google Maps Platform Places API politikaları resmî sayfalarından okundu, LinkedIn'in sağlayıcılara açtığı davalar ve Sales Navigator sınırları "orijinal pakete göre" işaretlendi; Türkiye veri kaynakları (Ticaret Sicili Gazetesi, KAP, TOBB ve odalar, sektör dernekleri, fuar katılımcı listeleri, Google İşletme Profili, EKAP, iş ilanları, pazaryeri mağazaları) resmî sayfalarıyla eklendi, Türk veri sağlayıcısı adı verilmedi; global araç bilgileri "orijinal pakete göre" korundu, dolar fiyatları çıkarıldı; Yelp ve ABD sicil kaynakları (SEC bildirimleri, eyalet kayıtları, NAICS) Türkiye karşılıklarıyla (KAP, Ticaret Sicili Gazetesi, NACE) değiştirildi; aday tablosuna tacir/esnaf dayanağı, ticaret unvanı, şirket türü ve toplama tarihi sütunları eklendi, CSV sütun adları Türkçeleştirildi; referanslar Türkçe adla uyarlandı (`compliance.md` → `uyum-ve-kvkk.md`, `data-sources.md` → `veri-kaynaklari.md`, `account-research.md` → `hesap-arastirmasi.md`, `b2b-prospecting.md` → `b2b-aday-bulma.md`, `enrichment-playbook.md` → `zenginlestirme-rehberi.md`, `sourcing-and-enrichment.md` → `kaynak-bulma-ve-zenginlestirme.md`); ikinci adımda kalan dört referans uyarlandı (`demand-signals.md` → `talep-sinyalleri.md`, `signal-plays.md` → `sinyal-oyunlari.md`, `local-prospecting.md` → `yerel-isletme-aday-bulma.md`, `saas-prospecting.md` → `saas-aday-bulma.md`) ve bütün bağlantılar tamamlandı: sinyal oyunlarına Türkiye'de satın alma sinyalleri tablosu (EKAP ihale ve sonuç ilanları yalnız KİK ve EKAP sayfalarının gösterdiği kadarıyla, Ticaret Sicili Gazetesi kuruluş ve değişiklik ilanları, KAP özel durum açıklamaları, iş ilanları, yatırım haberleri, pazaryeri mağazaları, Google İşletme Profili) ve kamu kurumuna erişimde temkin eklendi; LinkedIn veri dışa aktarma yolu ve 20 Aralık 2026 değişikliği yardım sayfasından okundu; alt işleyen listelerine Türk şirketlerinin KVKK aydınlatma metni ve çerez politikası karşılığı, açık oyunlarına çerez onayının etiket görünürlüğüne etkisi ve pazaryeri-site oyunu eklendi; bağlayıcıya ödemede vergi ve düzenlenmiş meslek uyarısı eklendi; talep sinyali dalına Türkçe topluluklar ve arama kalıpları, Şikayetvar'da sinyalin şikâyet edilen işletmeye ait olduğu kuralı, B2C'de onaysız ileti yasağı, forumda adsız tanıtım ve WhatsApp'tan soğuk yazma temkini eklendi, orijinalin `last30days`, `social-fetch`, `deep-research` araçları "bu pakette yok" diye işaretlendi; yerel işletme dalında Yelp, ABD rehberleri ve eyalet kayıtları Türk kategorileri, il/ilçe hedeflemesi, Instagram ve sipariş/randevu platformları, oda listeleri ve Ticaret Sicili Gazetesi ile değiştirildi, düzenlenmiş meslekler (sağlık, avukatlık, emlak) uyarısı, "Kalıcı olarak kapalı" bilgisi (Google yardım sayfası) ve telefon, WhatsApp, yüz yüze erişim için `pazarlama:sms-ve-whatsapp` ve mevzuat bağlantılı temkinli yol eklendi; orijinaldeki "Place ID saklama" uyarısı Places API politikasına göre düzeltildi; SaaS dalına Türk altyapı ve ödeme sinyalleri, Türk girişim medyası, Türk SaaS alıcısı için rakamsız kontrol soruları eklendi, GitHub aracının taşınmadığı belirtildi; global araç bilgileri ve orijinaldeki oranlar (kazanma oranı, kampanya büyüklüğü, GitHub e-posta oranı, büyüme eşikleri) "orijinal pakete göre" korundu, yeni istatistik eklenmedi; `evals/` taşınmadı.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — prospecting v1.8.0 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
