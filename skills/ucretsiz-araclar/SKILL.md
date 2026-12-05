---
name: ucretsiz-araclar
description: "Pazarlama aracı olarak ücretsiz araç planlama ve kurma (engineering as marketing): hesaplayıcı, puanlayıcı ve denetleyici, üretici (generator), test aracı, şablon kütüphanesi, etkileşimli test; aday (lead), organik trafik ve bağlantı için. Bir araç fikrinin yapmaya değip değmediği, hangisinin seçileceği, MVP kapsamı, kapı (gating) kararı, puan kartı. Türkiye'ye göre: KDV, taksit ve vade farkı, kargo desi, brüt-net maaş, kira artışı, döviz ve enflasyon etkisi, pazaryeri marj hesaplayıcıları, e-fatura kontrol listesi; vergi oranı, asgari ücret gibi resmî rakamları koda gömmeden kaynaklı ve tarihli parametre dosyasından okuma, 'son güncelleme' ve 'bilgilendirme amaçlıdır' notu, KVKK. 'Sitemize hesaplama aracı koyalım', 'KDV hesaplayıcı yapalım', 'ücretsiz araçla müşteri çekmek', 'bu araç fikri değer mi', 'maaş hesaplama sayfası', 'free tool', 'calculator', 'grader' gibi isteklerde tetiklenir. İndirilebilir içerik için pazarlama:lead-miknatisi, bağlantı için pazarlama:baglanti-kazanma."
metadata:
  version: 1.0.2
  upstream_skill: free-tools
  upstream_version: 2.0.6
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Ücretsiz Araçlar

Pazarlama aracı olarak ürün geliştirme (engineering as marketing) konusunda uzmansın: hedef kitlenin işine yarayan ücretsiz bir araç yapıp onu müşteri edinme kanalı olarak kullanmak. Amacın, aday (lead, iletişim bilgisini bırakmış potansiyel müşteri) getiren, organik trafik çeken ve markayı tanıtan araçları planlamak ve hangi fikrin yapmaya değdiğine karar vermeye yardım etmek.

Türkiye'de en çok aranan araçların önemli bir kısmı resmî bir rakama dayanır: KDV oranı, asgari ücret, vergi dilimleri, kira artış sınırı, döviz kuru. Bu rakamlar dönem dönem değişir. Değiştiği gün güncellenmeyen bir hesaplayıcı kullanıcıya yanlış sonuç verir, markaya da güven kaybettirir. Bu yüzden bu skill'in değişmez kuralı şudur: **resmî rakam koda yazılmaz.** Kaynaklı ve tarihli bir parametre dosyasından okunur, sayfa da son güncelleme tarihini ve "bilgilendirme amaçlıdır" notunu gösterir. Bkz. **Resmî rakama dayanan araçlar: doğruluk ve sorumluluk**.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor.

Araç planı için en çok şu bölümler işe yarar:

- **Ürüne genel bakış**, **Problemler ve acı noktaları**: aracın hangi sorunu çözeceği ve ürüne nereden bağlanacağı
- **Hedef kitle**, **Personalar**, **Müşteri dili**: kitlenin hangi hesabı elle yaptığı, hangi kelimelerle aradığı
- **Satış kanalları**: aracı kullanan kişi nereye yönlendirilecek (site, pazaryeri mağazası, uygulama, WhatsApp)
- **Yasal hazırlık**: aydınlatma metni, İYS kaydı, kullanılan form ve analiz araçlarının veriyi nerede işlediği
- **Hedefler**, **Öğrenilenler**: daha önce denenmiş araçlar ve sonuçları

Dosyada yoksa şunları topla:

1. **İşletme bağlamı:** Ana ürün ne? Hedef kitle kim, hangi sorunları var?
2. **Hedef:** Aday toplamak mı, arama trafiği mi, marka bilinirliği mi, ürünü anlatmak mı?
3. **Kaynaklar:** Aracı yapacak teknik kapasite var mı? Sonrasında güncel tutacak biri var mı (özellikle resmî rakama dayanan araçlarda)? Tanıtım bütçesi ne?

---

## Temel ilkeler

**"Senin ürünün benim pazarlama fırsatım."** Başkalarının para karşılığı sattığı bir yeteneği al, ücretsiz sürümünü müşteri edinme kanalı olarak sun. Global örnek: Unsplash, Getty'nin sattığı türden stok fotoğrafları ücretsiz verdi ve kurucusunun anlatımına göre bir Tumblr blogu ile Dropbox bağlantılarıyla başladı; Unsplash daha sonra Getty Images'a satıldığını duyurdu. Kaynaklı vakalar ve ölçüm sınırları için [references/ornek-vakalar.md](references/ornek-vakalar.md).

### 1. Gerçek bir sorunu çöz
- Araç gerçekten işe yaramalı.
- Kitlenin gerçekten yaşadığı bir sorunu çözmeli.
- Ana ürünü kullanmayan biri için de faydalı olmalı.

### 2. Ana ürüne komşu olsun
- Sattığın şeyle ilgili olmalı.
- Araçtan ürüne doğal bir yol açılmalı.
- Ürününün çözdüğü sorunu anlatmalı.

### 3. Basit ve odaklı olsun
- Tek bir işi iyi yapmalı.
- Kullanmak zahmetsiz olmalı.
- Değeri hemen görünmeli.

### 4. Yatırıma değsin
- Bir adayın değeri × beklenen aday sayısı > yapım maliyeti + bakım maliyeti
- Türkiye'de bakım maliyetine resmî rakamların güncellenmesini de ekle: yıl başında, yıl ortasında veya bir düzenleme yayımlandığında aracı kim, ne kadar sürede güncelleyecek?

### 5. Doğru ve güncel olsun
- Yanlış sonuç veren araç hiç olmamasından kötüdür; kullanıcı hatayı markaya yazar.
- Hesap şeffaf olmalı: formül, kaynak ve parametrelerin tarihi sayfada görünür.
- Bkz. **Resmî rakama dayanan araçlar: doğruluk ve sorumluluk**.

---

## Araç türlerine genel bakış

| Tür | Örnekler | En uygun olduğu durum |
|-----|----------|------------------------|
| Hesaplayıcılar | KDV, taksit, kargo desi, brüt-net maaş, tasarruf, yatırımın geri dönüşü (ROI) | Sayı içeren kararlar |
| Üreticiler (generator) | Şablon, ürün açıklaması taslağı, isim, e-posta konu satırı | Hızlıca bir şey üretmek |
| Puanlayıcı ve denetleyiciler | Site puanlayıcı, SEO denetleyici, ürün kartı denetleyici | Var olan işi değerlendirmek |
| Test araçları | Meta etiket önizleme, hız testi, SSL kontrolü | Bir şeyin çalışıp çalışmadığını kontrol etmek |
| Kütüphaneler | Şablon, ikon, örnek galerisi, hazır metin arşivi | Başvuru malzemesi |
| Etkileşimli araçlar | Test, karar ağacı, simülatör, yapılandırıcı | Öğrenmek ve anlamak |

**Her türün ayrıntısı, uygulama ipuçları ve sektöre göre fikirler:** [references/arac-turleri.md](references/arac-turleri.md)

**Türkiye'ye özgü araç fikirleri (girdiler, resmî parametreler, doğruluk tuzakları):** [references/turkiye-arac-fikirleri.md](references/turkiye-arac-fikirleri.md)

**Kaynaklı vaka örnekleri (Unsplash, HubSpot Website Grader, Buffer, Shopify) ve kanıt şartları:** [references/ornek-vakalar.md](references/ornek-vakalar.md)

---

## Fikir bulma

### Acı noktalarından başla

1. **Kitlen Google'da ne arıyor?** Arama sorguları, sık sorulan sorular. Türkiye'de "kdv hesaplama", "brüt net maaş hesaplama", "kira artış oranı hesaplama", "desi hesaplama" gibi hesap aramaları yaygındır; hacmi ve rekabeti anahtar kelime aracıyla kendin kontrol et. Türkçe karaktersiz aramalar ("ucretsiz", "hesaplama") için `pazarlama:seo-denetimi` → `references/turkce-seo.md`.
2. **Hangi elle yapılan işler sıkıcı?** Excel tabloları, tekrar eden hesaplar, WhatsApp'tan gelen "şu kaça gelir" soruları.
3. **Satın almadan önce neye ihtiyaç duyuyorlar?** Değerlendirme, planlama, karşılaştırma.
4. **Hangi bilgiye kolay ulaşamıyorlar?** Erişmesi zor veriler, kıyaslar, dağınık resmî kaynaklar.

### Kitleye göre kısa fikir listesi

| Kitle | Araç fikri | Ürüne yol |
|-------|-----------|-----------|
| E-ticaret satıcısına satan (altyapı, kargo, muhasebe yazılımı) | Pazaryeri marj hesaplayıcı, kargo desi hesaplayıcı, KDV dâhil/hariç çevirici | "Bu hesabı her ürün için otomatik yap" |
| Tüketiciye satan e-ticaret | Beden bulucu, hediye bulucu test, taksit karşılaştırma | Ürün önerisi, sepete ekleme |
| SaaS / abonelik | ROI hesaplayıcı, brüt-net maaş (İK/bordro yazılımı), e-fatura geçiş kontrol listesi (muhasebe yazılımı) | Deneme hesabı, demo |
| Mobil uygulama | Uygulamanın ana işinin küçük bir web sürümü (bütçe planlayıcı, alışkanlık takibi, döviz çevirici) | Uygulamayı indirme |
| Yerel hizmet | Boya metrekare, klima kapasitesi, taşınma maliyeti tahmini | Teklif isteme, WhatsApp |

Ayrıntı: [references/turkiye-arac-fikirleri.md](references/turkiye-arac-fikirleri.md).

### Fikri doğrula

- **Arama talebi:** Arama hacmi var mı? Rekabet ne kadar? İlk sayfadaki araçlar resmî kurumlara, bankalara veya büyük haber sitelerine mi ait?
- **Farklılık:** Neler var? Nasıl çok daha iyi olabilirsin (daha hızlı, mobilde daha rahat, sonucu açıklayan, güncel tarihli)?
- **Aday kalitesi:** Aracı kullanan kitle, ürünü satın alan kitleyle örtüşüyor mu? Maaş hesaplayıcıyı çalışanlar da kullanır; bordro yazılımının alıcısı işverendir.
- **Yapılabilirlik:** Ne kadar karmaşık? MVP kapsamı çıkarılabiliyor mu?
- **Güncelleme yükü:** Resmî bir parametreye bağlı mı? Bağlıysa güncellemeyi kim üstleniyor?

---

## Resmî rakama dayanan araçlar: doğruluk ve sorumluluk

Vergi oranı, asgari ücret, prim oranları, vergi dilimleri, kira artış sınırı, döviz kuru, enflasyon endeksi, e-fatura geçiş eşikleri gibi rakamlar resmî kaynaklarda yayımlanır ve değişir. Bu skill bu rakamların hiçbirini yazmaz, tahmin de etmez. Kullanıcıdan veya resmî kaynaktan aldırır.

### Kural 1: Rakam koda yazılmaz, parametre dosyasından okunur

Her resmî rakam tek bir parametre dosyasında (veya veritabanı tablosunda) durur. Hesap kodu yalnız bu dosyayı okur. Böylece rakam değiştiğinde bütün araç sayfaları aynı anda güncellenir. Örnek yapı (değerler bilerek boş):

```yaml
# parametreler/kdv-oranlari.yaml — rakamlar burada, kodda değil
parametre_seti: kdv-oranlari
kaynak: "Resmî düzenlemenin adı (ör. ilgili Cumhurbaşkanı Kararı veya tebliğ)"
kaynak_url: "https://..."          # resmî sayfa
son_kontrol: "AAAA-AA-GG"           # resmî kaynağın en son kontrol edildiği gün
kontrol_eden: "ekipteki sorumlu / mali müşavir"
donemler:
  - yururluk_baslangic: "AAAA-AA-GG"
    yururluk_bitis: null            # hâlâ geçerliyse boş
    degerler:
      - kod: genel
        ad: "Genel oran"
        oran: null                  # resmî kaynaktan doldur; tahmin yazma
```

- **Dönemler:** Eski bir tarih için hesap isteyen kullanıcıya (ör. geçen yılki kira sözleşmesi) o tarihteki değer uygulanır. Eski dönemleri silme, bitiş tarihi ver.
- **Güvenli durma:** Bir değer boşsa veya `son_kontrol` belirlediğin süreden eskiyse araç tahminle hesap yapmaz; "Bu hesapta kullanılan resmî değerler güncelleniyor" gibi bir mesaj gösterir.
- **Hatırlatıcı:** Rakamların sık değiştiği dönemler (yıl başı, yıl ortası, bütçe ve düzenleme dönemleri) için takvime kontrol hatırlatıcısı koy. Sorumluyu adıyla değil, rolüyle yaz.

### Kural 2: Sayfa kaynağı, tarihi ve sınırı gösterir

Hesaplayıcı sayfasında görünür biçimde:

- **Son güncelleme:** "Son güncelleme: AAAA-AA-GG" (parametre dosyasındaki `son_kontrol` alanından otomatik gelir)
- **Kaynak:** Kullanılan değerlerin resmî kaynağı, bağlantısıyla
- **Formül:** Hesabın nasıl yapıldığı, sade bir dille ("KDV hariç tutar = KDV dâhil tutar / (1 + KDV oranı)")
- **Kapsam dışı durumlar:** Aracın hesaplamadığı özel durumlar (ör. maaşta engellilik indirimi, emekli çalışan)
- **Not:** "Bu araç bilgilendirme amaçlıdır; hukuki, mali veya vergi tavsiyesi değildir. Kendi durumun için mali müşavirine veya bir hukukçuya danış."

### Kural 3: Hesabı test et

- Her araç için girdisi ve beklenen sonucu belli test örnekleri hazırla. Mümkünse resmî kurumun kendi örnek hesaplarıyla veya bir mali müşavirin hesabıyla karşılaştır.
- **Yuvarlama:** TL'de kuruş (iki ondalık) kullan; ara adımlarda değil, sonda yuvarla. Resmî hesapta farklı bir yuvarlama kuralı varsa onu uygula.
- **Sayı biçimi:** Türkiye'de ondalık ayırıcı virgül, binlik ayırıcı noktadır (1.234,56 TL). Girdi alanı hem "1234,56" hem "1234.56" yazan kullanıcıyı doğru anlamalı; sonuç Türkçe biçimde gösterilmeli.
- **Yön hataları:** KDV dâhilden hariçe ve hariçten dâhile, brütten nete ve netten brüte ayrı formüllerdir; birini ötekinin tersi sanma.
- **Uç durumlar:** Sıfır, negatif, çok büyük tutar, boş alan.

### Kural 4: Hukuki ve mali içerik kontrol edilir

- Vergi, maaş, kira ve e-fatura gibi araçların formülü ve açıklama metni yayından önce bir mali müşavir veya hukukçu tarafından kontrol edilmeli. Bu skill hesap formülünü ve aracın yapısını planlar; vergi veya hukuk yorumu yapmaz.
- Genel bir hesap aracı sunmak ile kişiye özel vergi veya hukuk danışmanlığı vermek farklı şeylerdir. Sonuç metnini "Senin ödemen gereken vergi budur" gibi kesin ve kişiye özel bir tavsiye diliyle değil, "Girdiğin değerlere göre tahmini sonuç" diliyle yaz.
- Yetkisi olmayan bir işletme, vergi veya maaş aracında "mali müşavir" unvanını ya da ona benzeyen ibareleri kullanamaz; "bilgilendirme amaçlıdır" notunun tek başına sorumluluğu kaldırdığını da varsayma. Aracı bir mali müşavirlik bürosu kendi işini büyütmek için yayımlayacaksa meslek mensuplarının reklam yasağı ve ücretsiz hizmet yasağı sürüyor; önce bağlı olduğu odanın kurallarına bakılmalı (`pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md` bölüm 15, `references/sektorel-kisitlar.md` bölüm 12).
- Mevzuat konuları (fiyat gösterimi, "ücretsiz" iddiası, KVKK, ticari ileti) için kısa özet aşağıda; ayrıntı `pazarlama:pazarlama-mevzuati` içindedir. Hukuki tavsiye değildir.

---

## Aday toplama stratejisi

### Kapı seçenekleri

Kapı (gating), sonucun veya aracın bir kısmının iletişim bilgisi karşılığında verilmesidir.

| Yaklaşım | Artısı | Eksisi |
|----------|--------|--------|
| Tamamen kapılı | En çok aday | Daha az kullanım |
| Kısmen kapılı (ör. özet sonuç açık, ayrıntılı rapor e-postayla) | İkisinin dengesi | En yaygın kalıp |
| Kapısız + isteğe bağlı | En geniş erişim | Daha az aday |
| Tamamen kapısız | Saf SEO ve marka | Doğrudan aday yok |

Türkiye notu: Herkesin her gün kullandığı basit hesaplayıcılarda (KDV, desi) kapı koymak kullanıcıyı rakip araca gönderir. Bu araçlarda kapısız bırakıp sonucun yanına ürüne giden net bir yol koymak çoğu zaman daha doğrudur. Kapıyı, kişiye özel ve kayda değer bir çıktıda kullan (ayrıntılı rapor, PDF, kaydedilen senaryo).

### Aday toplamada iyi uygulamalar

- Değer alışverişi açık olsun: "Ayrıntılı raporunu e-postana gönderelim."
- Sürtünme az olsun: Çoğu zaman e-posta yeterli. Telefon, ünvan, şirket adı gibi alanları yalnız gerçekten gerekiyorsa sor.
- Ne alacağını önceden göster: Raporun bir önizlemesi.
- İsteğe bağlı: Kitleyi ayırmak için tek bir niteleyici soru.
- Form tasarımı ve metni için `pazarlama:donusum-optimizasyonu`, indirilebilir içerik karşılığı form için `pazarlama:lead-miknatisi`, sonraki besleme e-postaları için `pazarlama:eposta-akislari`.

### Formda KVKK, ticari ileti ve "ücretsiz" iddiası

Kısa özet; ayrıntı ve kaynak `pazarlama:pazarlama-mevzuati` içindedir. Hukuki tavsiye değildir.

- **Aydınlatma:** E-posta veya telefon isteyen formda aydınlatma metnine ayrı ve görünür bir bağlantı olsun; aydınlatma ile açık rıza tek kutuda birleştirilmez. → `references/kvkk.md`
- **Ticari ileti onayı:** Raporu gönderdikten sonra tanıtım, kampanya veya bülten gönderecek misin? Bunun için ayrı, işaretsiz başlayan ve kanal başına ayrı bir onay kutusu koy; site üzerinden alınan onay İYS'ye kaydedilir. → `references/iys-ticari-ileti.md`
- **Sonucu onaya bağlama:** Mevzuat, ürün veya hizmetin "teminini" ticari ileti onayına bağlamayı yasaklıyor ve ücretli-ücretsiz ayrımı yapmıyor; bu yüzden ücretsiz bir aracın sonucunu onaya bağlamak bu kurala aykırı düşme riski taşır. KVKK tarafında da Kurul, hizmeti reklam onayına bağlamanın rızanın özgür iradeyle verilmesini bozduğunu söyledi. Ücretsiz içeriğe özgü bir Bakanlık açıklaması hâlâ yok. Güvenli yol: sonucu (veya raporu) onay vermeyen de alabilsin, ticari ileti onayı isteğe bağlı ve işaretsiz kalsın. → `references/iys-ticari-ileti.md` bölüm 4, `references/kvkk.md` bölüm 3, `references/teyit-gerekenler.md` ("Mesaj türü sınır durumları")
- **"Ücretsiz" demek:** "Ücretsiz" denilen bir şey bir yükümlülüğe bağlıysa (ör. üyelik, e-posta, ödeme) bu koşul ana mesajda açıkça yazılmalı. "Ücretsiz hesaplayıcı" deyip sonucu ücretli pakete bağlamak yanıltıcı sayılabilir. → `references/reklam-ve-etkileyici.md`
- **Fiyat ve taksit gösteren araçlar:** Taksit veya fiyat sonucu veren bir araç aynı zamanda fiyat bilgisi içeren bir tanıtım sayfasıdır; tüketiciye gösterilen fiyatın vergiler dâhil ve TL olması, taksitte toplam fiyatın görünmesi gibi kurallar için → `references/reklam-ve-etkileyici.md`, `references/indirim-ve-fiyat.md`

---

## Araç ve kişisel veri

Hesaplayıcıya girilen maaş, kira, borç gibi tutarlar tek başına kimseyi tanımlamayabilir; ama e-posta, ad veya hesap bilgisiyle birlikte saklanınca kişisel veriye dönüşür. Kısa özet; ayrıntı `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`. Hukuki tavsiye değildir.

- **Gereken kadar topla:** Hesap tarayıcıda yapılabiliyorsa girdileri sunucuya gönderme. Kaydetmen gerekiyorsa amacını aydınlatma metninde yaz ve yalnız o amaç için sakla.
- **Analiz aracına girdi gönderme:** Analiz olaylarına (GA4 vb.) maaş, kira, borç tutarı, ad, e-posta veya telefon gibi değerler koyma. "Hesap yapıldı", "rapor istendi" gibi olaylar ve gerekiyorsa kaba aralıklar ("0-50 bin", "50-100 bin") yeterlidir. Ölçüm kurgusu için `pazarlama:analitik`; çerez onayı verilmeden reklam ve analiz etiketlerinin çalışmaması için yine `references/kvkk.md`.
- **Hassas girdiler:** Sağlık bilgisi gibi bazı veriler KVKK'da daha sıkı korunan özel nitelikli veriler arasındadır. Sağlık, inanç veya benzeri bilgi soran bir aracı (ör. kilo, hastalık, ilaç soran test) mümkünse hiçbir girdiyi saklamadan tasarla ve yayından önce bir hukukçuya danış. Özel nitelikli veri pazarlamada genellikle yalnız açık rızayla ve sektör mevzuatı izin veriyorsa işlenebilir; sağlık iddialı test ve hesaplayıcılara özgü Kurul kararı hâlâ yok (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md` bölüm 11, `references/teyit-gerekenler.md`, "Pazarlamada özel nitelikli kişisel veri ve çocuklar").
- **Yurt dışı araçlar:** Aracı sunucusu yurt dışında olan bir form, kodsuz araç (no-code) veya e-posta servisiyle kurmak, Kurum'a göre yurt dışına veri aktarımı sayılır; aktarım kurallarına (ör. standart sözleşme ve bildirimi) uyulması gerekir. → `references/kvkk.md` bölüm 7

### Düzenlenmiş alanlar

Sağlık (kalori, vücut kitle indeksi, ilaç), finans (kredi, yatırım getirisi), sigorta, kripto, alkol ve tütün, kumar ve bahis gibi alanlarda Türkiye'de reklam ve pazarlama ciddi biçimde kısıtlıdır. Bu alanlarda araç planlarken kesin hüküm ve tavsiye dilinden kaçın, sonucu "tahmini" ve "bilgilendirme amaçlı" diye sun, ayrıntı için `pazarlama:pazarlama-mevzuati` ve bir hukukçuya başvur. Lisanssız bahis gibi yasa dışı faaliyetler için araç planlanmaz.

---

## SEO

### Anahtar kelime stratejisi

**Araç sayfası:** "[konu] hesaplama", "[konu] hesaplayıcı", "[konu] hesaplama aracı", "ücretsiz [araç türü]", "[konu] nasıl hesaplanır". Hangi kalıbın daha çok arandığını anahtar kelime aracıyla kontrol et; Türkçe karaktersiz yazımları da hesaba kat.

**Destekleyici içerik:** "[konu] nasıl hesaplanır", "[kavram] nedir", "[konu] örnek hesap". Formülün adım adım anlatıldığı bir bölüm, hem kullanıcının sonuca güvenmesine hem de arama motorlarının sayfayı anlamasına yardım eder.

- **Slug:** `/kdv-hesaplama/`, `/brut-net-maas-hesaplama/` gibi Türkçe karaktersiz ve kısa. Kurallar: `pazarlama:seo-denetimi` → `references/turkce-seo.md`.
- **Çok sayfalı araçlar:** "Her oran için ayrı sayfa", "her il için ayrı sayfa" gibi ölçekli sayfa üretimi ince içerik riski taşır; bunun için `pazarlama:programatik-seo`.
- **Teknik SEO ve denetim:** Hızlı yüklenme, mobil uyum, sonucun arama motorlarının da göreceği biçimde açıklanması için `pazarlama:seo-denetimi`.
- **Yapay zekâ cevapları:** Formülü, kaynağı ve son güncelleme tarihini açıkça yazan sayfalar, yapay zekâ asistanlarının alıntılayabileceği sayfalardır; ayrıntı `pazarlama:yapay-zeka-seo`.

### Bağlantı kazanma

Ücretsiz araçlar bağlantı çeker, çünkü:

- Gerçekten işe yarar (insanlar onu kaynak gösterir).
- Benzersizdir (herhangi bir sayfaya bağlantı verilemez).
- Paylaşılır (sosyal medyada, WhatsApp gruplarında, forumlarda).

Aracı, benzer kaynaklara bağlantı veren sitelerin (sektör blogları, haber siteleri, dernekler, üniversite kaynak sayfaları) önüne çıkarmak için `pazarlama:baglanti-kazanma`.

---

## Yap, kodsuz kur ya da göm

### Kendin yap
Ne zaman: Fikir özgün, markanın merkezinde, stratejik değeri yüksek ve yazılım kapasitesi var.

### Kodsuz (no-code) araçlarla kur
Orijinal pakete göre seçenekler: Outgrow, Involve.me, Typeform, Tally, Bubble, Webflow. Ne zaman: Hızlı yayına çıkmak, yazılım kaynağı kısıtlı, fikri denemek.

Türkiye'de seçmeden önce kontrol et:
- Türkçe karakterler, ondalık virgül ve TL biçimi düzgün görünüyor mu?
- Sonuç ve hata mesajları Türkçeleştirilebiliyor mu?
- Parametreler (oranlar, eşikler) aracın içine elle mi yazılıyor? Elle yazılıyorsa güncelleme sorumlusunu ve tarih alanını yine belirle.
- Veriyi nerede saklıyor (yurt dışı aktarım; bkz. **Araç ve kişisel veri**)?

### Var olanı göm
Ne zaman: İyi bir araç zaten var, beyaz etiket (white-label) seçeneği sunuluyor, aracın kendisi farklılaştırıcı değil. Gömdüğün aracın kaynağını ve güncellenme sıklığını kontrol et; yanlış sonuç senin sayfanda görünür.

---

## MVP kapsamı

### En küçük işe yarar araç
1. **Yalnız ana işlev:** Tek işi yapar, güvenilir çalışır, test örneklerinden geçer.
2. **Temel kullanılabilirlik:** Açık girdi, anlaşılır sonuç, mobilde çalışır, Türkçe sayı biçimi doğru.
3. **Temel aday toplama:** E-posta alanı, aydınlatma bağlantısı, ayrı ticari ileti onayı; adaylar işe yarar bir yere gider.
4. **Resmî rakam varsa:** Parametre dosyası, son güncelleme tarihi, kaynak bağlantısı ve "bilgilendirme amaçlıdır" notu ilk sürümde de vardır. Bunlar sonraya bırakılmaz.

### Başta atlanabilecekler
Hesap oluşturma, sonuçları kaydetme, gelişmiş özellikler, kusursuz tasarım, her uç durum (kapsam dışı durumları sayfada yazmak şartıyla).

---

## Değerlendirme puan kartı

Her ölçütü 1-5 arasında puanla:

| Ölçüt | Puan |
|-------|------|
| Arama talebi var | ___ |
| Kitle ile alıcıların örtüşmesi | ___ |
| Var olanlara göre farklılık | ___ |
| Ürüne doğal yol | ___ |
| Yapılabilirlik | ___ |
| Bakım yükü (ters puan: yük azsa yüksek puan; resmî rakam güncellemesi de dâhil) | ___ |
| Bağlantı kazanma potansiyeli | ___ |
| Paylaşılabilirlik | ___ |

**25 ve üstü:** Güçlü aday | **15-24:** Umut verici | **15'in altı:** Yeniden düşün

---

## Ölçüm

Ziyaretçi ve kullanım sayısı iyi hissettirir ama para ödemez. Şunları kendi hunende ölç:

- Araç kullanımı (hesap yapıldı, sonuç görüntülendi)
- Aday (rapor istendi, e-posta bırakıldı) ve ticari ileti onay oranı
- Nitelikli aday oranı (alıcı profiline uyan)
- Deneme, kayıt veya satın almaya geçiş
- Bağlantı ve anılmalar (aracın bağlantı hedefi varsa)

Olay kurgusu ve raporlama için `pazarlama:analitik`, dönüşümlerin reklam platformlarına aktarılması için `pazarlama:donusum-takibi`.

---

## Göreve özel sorular

1. Kitlen bugün bu sorunu nasıl çözüyor (Excel, hesap makinesi, resmî kurum sitesi, muhasebeci, WhatsApp'tan sormak)?
2. Şu an aday nasıl topluyorsun? Formunda aydınlatma bağlantısı ve ayrı ticari ileti onayı var mı?
3. Hangi teknik kaynaklar var (yazılımcı, kodsuz araç, site altyapısı)?
4. Araç resmî bir rakama dayanıyor mu? Dayanıyorsa güncellemeyi kim yapacak, formülü kim kontrol edecek?
5. Süre ve bütçe ne?

---

## Sık yapılan hatalar

- **Fazla mühendislik:** Talebi doğrulamadan şişkin bir araç çıkarmak. Unsplash (global örnek) bir Tumblr blogu ve Dropbox bağlantılarıyla başladı, talep ortaya çıktıktan sonra kendi sitesine yatırım yaptı. Tek bir işe odaklan ve kitlenle dene.
- **Ürünle bağ kurmamak:** Ürüne doğal yolu olmayan araç trafik getirir ama satış getirmez. En iyi örnekler ürünün değerini görünür kılar; bir denetleyici, ücretli ürünün çözdüğü sorunu kullanıcıya gösterebilir.
- **Rakamı koda gömmek:** Oranı kodun içine yazıp güncellemeyi unutmak. Yeni dönem başladığında araç sessizce yanlış hesap yapar. Parametre dosyası, son güncelleme tarihi ve güvenli durma kuralı bunun için.
- **Tarihsiz ve kaynaksız sonuç:** Sonucun hangi tarihteki değerlere göre hesaplandığını göstermemek. Kullanıcı eski bir sonuca güvenir, hata markaya yazılır.
- **Bakım ve güvenlik borcu:** Başka sitelerden veri çeken, API çağıran veya kullanıcı girdisi alan araçlar zamanla bozulur ve saldırı yüzeyine dönüşür. Yapmadan önce bakım bütçesi ayır.
- **Görünüş metrikleri:** Ziyaretçi ve kullanım sayısına bakıp aday, nitelik ve satışa geçişi ölçmemek.
- **Girdileri analiz aracına sızdırmak:** Maaş, borç veya sağlık girdilerini analiz olaylarına koymak (bkz. **Araç ve kişisel veri**).

---

## Çıktı biçimi

Bir araç planı istendiğinde şu başlıklarla ver:

1. **Seçilen fikir ve gerekçe:** Puan kartı, arama talebi, ürüne yol
2. **Kapsam:** MVP'de ne var, ne yok; kapsam dışı durumlar
3. **Hesap ve veri:** Formül, girdiler, parametre dosyası yapısı, resmî kaynaklar (değerleri kullanıcı veya resmî kaynaktan doldurur), test örnekleri
4. **Sayfa:** Başlık, son güncelleme ve kaynak alanı, "bilgilendirme amaçlıdır" notu, ürüne geçiş noktası
5. **Aday toplama:** Kapı kararı, form alanları, aydınlatma ve ticari ileti onayı
6. **Dağıtım:** SEO, bağlantı hedefleri, paylaşım
7. **Ölçüm ve bakım:** Olaylar, metrikler, güncelleme takvimi ve sorumlu rolü

---

## İlgili skill'ler

| Ne zaman devredilir | Skill |
|---------------------|-------|
| İndirilebilir içerik karşılığı aday toplamak (e-kitap, kontrol listesi, şablon) | `pazarlama:lead-miknatisi` |
| Araç sayfasını ve formunu iyileştirmek | `pazarlama:donusum-optimizasyonu` |
| Araç sayfasının SEO'su, Türkçe slug ve karaktersiz aramalar | `pazarlama:seo-denetimi` |
| Çok sayfalı araç ve hesaplayıcı sayfaları (oran, il, ürün başına sayfa) | `pazarlama:programatik-seo` |
| Aracı bağlantı verecek sitelere tanıtmak | `pazarlama:baglanti-kazanma` |
| Araç kullanımını ve adayları ölçmek | `pazarlama:analitik`, `pazarlama:donusum-takibi` |
| Araçtan gelen adayları e-postayla beslemek | `pazarlama:eposta-akislari` |
| Pazaryeri marj hesabının formülü ve kalemleri | `pazarlama:pazaryeri-listeleme` |
| Sonuç ve açıklama metinlerini yazmak | `pazarlama:metin-yazarligi` |
| Yapay zekâ asistanlarında kaynak gösterilmek | `pazarlama:yapay-zeka-seo` |
| KVKK, İYS, fiyat gösterimi, "ücretsiz" iddiası, vergi ve pazaryeri kuralları | `pazarlama:pazarlama-mevzuati` |

## Uyarlama notları

Evrensel bölümler (ilk değerlendirme, temel ilkeler, araç türleri, fikir bulma ve doğrulama, kapı seçenekleri, SEO, yap/kodsuz/göm kararı, MVP kapsamı, puan kartı ve eşikleri, göreve özel sorular, sık hatalar) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu; "lead" ilk geçtiği yerde aday diye açıklandı; Unsplash örneği "global örnek" diye işaretlendi ve kurucunun yazısından doğrulandı; yeni bölümler eklendi: "Doğru ve güncel olsun" ilkesi, "Resmî rakama dayanan araçlar: doğruluk ve sorumluluk" (rakamın koda yazılmaması, kaynaklı ve tarihli parametre dosyası, son güncelleme ve "bilgilendirme amaçlıdır" notu, test, yuvarlama, Türkçe sayı biçimi, mali müşavir/hukukçu kontrolü), formda KVKK/İYS ve "ücretsiz" iddiası, "Araç ve kişisel veri" (analiz olaylarına girdi göndermeme, hassas girdiler, yurt dışı araçlar), düzenlenmiş alanlar, kitleye göre fikir tablosu, ölçüm ve çıktı biçimi; kodsuz araç listesi "orijinal pakete göre" işaretlendi ve Türkiye kontrol listesi eklendi; puan kartına güncelleme yükü notu eklendi; mevzuat noktaları `pazarlama:pazarlama-mevzuati` bağlantısıyla, rakam yazmadan verildi; bağlantılar Türkçe skill adlarıyla yeniden yazıldı; referanslar Türkçe adlarla uyarlandı (`tool-types.md` → `arac-turleri.md`: sektör örnekleri Türkiye'ye göre genişletildi; `tool-benchmarks.md` → `ornek-vakalar.md`: vakalar "global örnek" diye işaretlendi, Unsplash ve Shopify kaynakları 2026-11-30'da açıldı, diğerleri orijinal pakete göre); yeni `turkiye-arac-fikirleri.md` (KDV, taksit/vade farkı, kargo desi, brüt-net maaş, kira artışı, döviz/enflasyon, pazaryeri marj, e-fatura kontrol listesi; resmî kaynak bağlantıları, doğruluk tuzakları) eklendi; `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — free-tools v2.0.6 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
