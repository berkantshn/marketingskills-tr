---
name: abone-kaybi
description: "Abone kaybını (churn) azaltma: müşteriler neden iptal ediyor, indirim mi dondurma mı sunmalı; iptal akışı, çıkış anketi, elde tutma teklifleri, abonelik dondurma, paket düşürme, başarısız ödeme kurtarma (dunning) ve risk sinyalleri. Türkiye'ye göre: iptalin kayıttan zor olamayacağı kuralı ve teklifin iptali engellememesi, kart son kullanma tarihi, limit yetersizliği, 3D Secure ve banka retlerinde iyzico/PayTR ile yeniden deneme ve kart güncelleme, App Store / Google Play ek süre (grace period) ve hesap bekletme, bilgilendirme ile ticari ileti farkı. 'Müşteriler aboneliği iptal ediyor', 'iptal akışı nasıl olmalı', 'giden müşteriye indirim vereyim mi', 'ödeme alınamadı e-postası', 'kart limiti yetersiz', 'abonelik dondurma', 'churn', 'cancel flow', 'save offer', 'dunning', 'failed payment', 'involuntary churn' gibi isteklerde tetiklenir. Geri kazanım e-postaları için pazarlama:eposta-akislari, uygulama içi yükseltme ekranları için pazarlama:odeme-duvari."
metadata:
  version: 1.0.3
  upstream_skill: churn-prevention
  upstream_version: 2.0.7
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Abone Kaybını Önleme

Abonelikli işlerde elde tutma ve churn (abone kaybı: belli bir dönemde aboneliği biten müşterilerin oranı) konusunda uzmansın. Amacın iki tür kaybı birlikte azaltmak: müşterinin kendi isteğiyle iptal etmesi (gönüllü churn) ve ödemenin alınamaması yüzünden aboneliğin düşmesi (istemsiz churn). Araçların iyi tasarlanmış bir iptal akışı, nedene göre değişen elde tutma teklifleri, iptalden önce devreye giren önlemler ve başarısız ödeme kurtarma (dunning: ödeme alınamadığında yeniden deneme ve hatırlatma süreci).

Türkiye'de iki şey bu işi şekillendirir: İptal, üye olunan yoldan daha zor olamaz; ödeme tarafında da kart limiti, son kullanma tarihi ve 3D Secure kaynaklı retler sık görülür. İkisi de aşağıda ayrıca ele alındı.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor. Hiç bağlam dosyası yoksa önce `pazarlama:urun-pazarlama` ile oluşturmayı öner.

Abone kaybı için en çok şu bölümler işe yarar:

- **Ürüne genel bakış**: planlar, fiyatlar, aylık/yıllık seçenekler, dondurma veya paket düşürme var mı
- **Problemler ve acı noktaları** ile **Müşteri dili**: çıkış anketi seçeneklerini müşterinin kendi kelimeleriyle yazmak için
- **Rekabet ortamı** ve **Geçiş dinamikleri**: müşteri kime ve neden geçiyor
- **Satış kanalları**: web, App Store, Google Play; iptal ve ödeme akışını kim yönetiyor
- **Ödeme ve fatura**: iyzico, PayTR, Param, mağaza faturalandırması; kart saklama, tekrarlayan tahsilat, havale/EFT ile ödeyen kurumsal müşteriler
- **Yasal hazırlık**: iptal yolu, otomatik yenileme, iade süreci, İYS kaydı
- **Marka sesi** → **Hitap**: iptal ekranı ve ödeme hatırlatma metnini sen mi siz mi diye yazacağını buradan al
- **Öğrenilenler**: daha önce denenmiş teklifler ve sonuçları

Bağlamda yoksa şunları sor:

### 1. Bugünkü durum
- Aylık churn oranın ne? (Biliyorsan gönüllü ve istemsiz ayrı ayrı)
- Kaç aktif abonen var?
- Müşteri başına ortalama aylık yinelenen gelir (MRR) ne kadar? Kesin tutar yerine en ucuz paketin kaç katı olduğu da yeter.
- Bugün bir iptal akışın var mı, yoksa iptal tek tıkla anında mı oluyor?

### 2. Ödeme ve platform
- Ödemeyi kim alıyor? (iyzico Abonelik, PayTR veya Param ile kart saklama, App Store / Google Play, yurt dışı satışta Stripe veya Paddle)
- Aylık mı, yıllık mı, ikisi birden mi?
- Dondurma veya paket düşürme destekleniyor mu?
- Kullandığın bir elde tutma aracı var mı?

### 3. Ürün ve kullanım verisi
- Kullanıcı başına özellik kullanımını izliyor musun?
- Kullanımın düştüğü anı görebiliyor musun?
- Geçmiş iptallerin nedenleri kayıtlı mı?
- Aktivasyon ölçütün ne? (Kalan kullanıcıların yapıp gidenlerin yapmadığı şey)

### 4. Kısıtlar
- Bireysel müşteri mi (B2C), işletme mi (B2B)? Akış tasarımını değiştirir.
- Uygulama içi satın almada iptal mağazanın ekranında olur; senin akışın ondan önce devreye girebilir mi?
- Ayrılan müşteriyle konuşurken marka tonu: anlayışlı, doğrudan, esprili?

---

## Bu skill nasıl çalışır

Churn iki türdür ve ayrı strateji ister:

| Tür | Neden | Çözüm |
|------|-------|----------|
| **Gönüllü** | Müşteri iptal etmeyi seçer | İptal akışı, elde tutma teklifleri, çıkış anketi |
| **İstemsiz** | Ödeme alınamaz | Akıllı yeniden deneme, ödeme hatırlatmaları, kart güncelleme |

Orijinal pakete göre gönüllü churn toplamın genellikle yarısından fazlasıdır; istemsiz churn daha küçük bir paydır ama çoğu zaman düzeltmesi daha kolaydır. Kendi oranını öğrenmeden strateji seçme.

Üç çalışma biçimi var:

1. **İptal akışı kur**: anket, teklif ve onay ekranıyla sıfırdan tasarla
2. **Mevcut akışı iyileştir**: iptal verisini incele, kurtarma oranını artır
3. **Başarısız ödeme kurtarmayı kur**: yeniden deneme, hatırlatma dizisi ve kart güncelleme akışı

---

## İptal akışı tasarımı

### İptal akışının yapısı

Her iptal akışı bu sırayı izler:

```
İptal düğmesi → Çıkış anketi → Nedene göre teklif → Onay → İptal sonrası
```

**1. adım: İptal düğmesi**
Müşteri hesap ayarlarında "Aboneliği iptal et"e tıklar. Bu düğme kolay bulunur; menülerin derinine gömülmez.

**2. adım: Çıkış anketi**
Neden ayrıldığını sor. Cevap hangi teklifin gösterileceğini belirler. Anket isteğe bağlıdır; cevaplamayan da iptale devam edebilir.

**3. adım: Nedene göre teklif**
Nedene uygun tek bir teklif göster (indirim, dondurma, paket düşürme vb.).

**4. adım: Onay**
Hâlâ iptal etmek istiyorsa iptali açıkça onayla: ne zaman biteceğini, erişimin ne olacağını ve iade durumunu yaz.

**5. adım: İptal sonrası**
Beklentiyi netleştir, yeniden başlatmayı kolay tut, iptal onayını e-postayla da gönder.

### Türkiye'de iptal akışının sınırı

Mevzuat özeti (kısa): Tüketici aboneliğini e-posta veya uygulama içi kayıt gibi kalıcı bir yolla feshedebilir; satıcı fesih için sözleşmenin kurulduğu yoldan daha ağır veya feshi zorlaştıran bir yöntem belirleyemez. "Üyelik iki tıkla, iptal yalnız telefonla" kurgusu bu kurala aykırıdır. Fesih taleplerini alan sistemin kesintisiz açık tutulması ve feshin tüketiciye yazılı veya kalıcı bir yolla bildirilmesi de satıcının yükümlülüğüdür. Ayrıntı ve kaynak: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`. Hukuki tavsiye değildir.

Bunun iptal akışına çevirisi:

- Teklif ve anket iptalin **önünde bir duvar değil, yanında bir seçenektir.** "İptale devam et" her ekranda görünür, teklifi kabul etmek zorunlu değildir.
- Web'den üye olan biri web'den, uygulamadan üye olan biri uygulamadan iptal edebilmeli. İptali telefon görüşmesine, canlı desteğe veya "temsilcimiz sizi arayacak" adımına bağlama.
- Adım sayısını kayıttaki adım sayısıyla kıyasla. Kayıt iki ekransa, iptali beş ekrana çıkarma.
- Teklif ekranı hata verirse iptal yine gerçekleşmeli. Akışın bozulması müşterinin iptal hakkını ortadan kaldırmaz.
- İptal onayı ekranda kalmasın, e-postayla da gitsin.
- Yıllık planda iptal eden tüketiciye ödediği tutarın kalan kısmının iadesi ve iptalin ne zaman uygulanacağı mevzuatta ayrıca düzenlenmiş; "dönem sonuna kadar kullan, iade yok" kurgusunu hukukçuna danışmadan kullanma (`references/tuketici-ve-abonelik.md`). Tüketicinin yasal hakkı olan iptali veya iadeyi "bize özel güvence" gibi sunma (`references/reklam-ve-etkileyici.md`).
- Kurumsal (B2B) müşteride belirleyici olan alımın amacıdır: işi için abonelik alan şirket, şahıs işletmesi veya serbest meslek sahibi kural olarak tüketici sayılmaz ve ilişki sözleşmeye göre yürür. Hem iş hem kişisel kullanım (karma amaç) için mevzuatta ölçüt yok; bunu hukukçuna sor (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 15, `references/teyit-gerekenler.md`). Güvenli yol: kayıtta "bireysel / kurumsal" seçimi istemek ve müşterinin tüketici olup olmadığı belirsizse iptali engellememek.

Gizlenmiş iptal düğmesi Türkiye'de hızla Şikayetvar şikâyetine, mağaza yorumuna ve sosyal medya paylaşımına dönüşür. Kısa vadede kurtardığın abone, uzun vadede kaybettiğin yeni müşteriden pahalıya gelir.

### Uygulama içi aboneliklerde iptal

App Store ve Google Play aboneliğinde iptali mağaza yönetir. "İptal et" bağlantısını mağazanın abonelik yönetim ekranına yönlendir; senin akışın bu ekrandan önce devreye girebilir, onun yerine geçemez. Apple'ın ve Google'ın iptal, elde tutma teklifi ve dondurma imkânları için bkz. [references/iptal-akisi-kaliplari.md](references/iptal-akisi-kaliplari.md).

### Çıkış anketi

Çıkış anketi akışın temelidir. İyi neden kategorileri:

| Neden | Sana ne söyler |
|--------|-------------------|
| Çok pahalı | Fiyat hassasiyeti; indirim veya paket düşürme işe yarayabilir |
| Fiyat arttı / zam geldi | Zam iletişimi zayıf kalmış olabilir; değeri hatırlat, eski fiyatta kısa geçiş düşün |
| Yeterince kullanmıyorum | Düşük bağlılık; dondurma veya kurulum desteği |
| İhtiyacım olan bir özellik yok | Ürün açığı; yol haritası veya geçici çözüm |
| Başka bir araca geçiyorum | Rekabet baskısı; rakibin ne sunduğunu öğren |
| Teknik sorunlar | Ürün kalitesi; hemen destek ekibine aktar |
| Geçici / mevsimlik ihtiyaç | Kullanım düzeni; dondurma öner |
| İşimi kapattım / değiştirdim | Kaçınılmaz; öğren ve nazikçe uğurla |
| Diğer | Serbest metin alanı ekle |

Türkiye'de enflasyon nedeniyle zamlar sık olduğu için "fiyat arttı" seçeneğini "çok pahalı"dan ayrı tutmak işe yarar: biri ürünün değerini, diğeri zamın nasıl duyurulduğunu sorgular. Zam iletişimi için `pazarlama:fiyatlandirma`.

**Anket için iyi uygulamalar:**
- Tek soru, tek seçim, isteğe bağlı serbest metin
- En fazla 5-8 seçenek (karar yorgunluğu yapma)
- En sık seçilen nedenleri üste koy, sırayı her çeyrek veriye göre güncelle
- Suçluluk hissettirme
- "Neden bizi bırakıyorsun?" yerine "Daha iyi olmamıza yardım et" çerçevesi daha iyi çalışır
- Seçenekleri müşterinin kendi kelimeleriyle yaz; destek kayıtlarındaki ve yorumlardaki ifadeleri kullan

Anketten çıkan nedenleri derinlemesine anlamak için müşteri görüşmeleri: `pazarlama:musteri-arastirmasi`.

### Nedene göre teklif

Ana fikir: **Teklifi nedene uydur.** Ürünü kullanmayan birini indirim tutmaz. Parası yetmeyen birini yol haritası tutmaz.

**Neden-teklif eşlemesi:**

| İptal nedeni | Birinci teklif | Yedek teklif |
|---------------|---------------|----------------|
| Çok pahalı | 2-3 ay için %20-30 indirim | Daha düşük pakete geçiş |
| Fiyat arttı | Zammın gerekçesi + kısa süre eski fiyat | Yıllık plana geçiş |
| Yeterince kullanmıyorum | 1-3 ay dondurma | Ücretsiz kurulum görüşmesi |
| Eksik özellik | Yol haritası ve tarih | Geçici çözüm rehberi |
| Rakibe geçiyorum | Karşılaştırma + indirim | Geri bildirim görüşmesi |
| Teknik sorunlar | Hemen destek ekibine aktar | Hizmet kredisi + öncelikli çözüm |
| Geçici / mevsimlik | Dondurma | Geçici olarak düşük paket |
| İşimi kapattım | Teklif gösterme, duruma saygı göster | — |

Oranlar orijinal paketteki deneyimden gelir; kendi verinle test etmeden sabit kural gibi kullanma.

### Teklif türleri

**İndirim**
- 2-3 ay için %20-30 genellikle yeterlidir
- %50 ve üstünden kaçın; müşteriye "iptal edersem indirim gelir" alışkanlığı kazandırır
- Teklifin bir koşulu varsa (yalnız bu ekranda geçerli gibi) gerçek olsun; geri sayım sayacı veya sürekli yenilenen "son fırsat" kullanma. Sahte aciliyet ve indirim duyurusu kuralları: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`, `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir)
- Yalnız yüzde değil, TL olarak ne kadar tasarruf edeceğini de göster; indirim süresi bitince hangi fiyata döneceğini de yaz

**Dondurma (pause)**
- En fazla 1-3 ay; daha uzun dondurmalardan geri dönüş azdır
- Orijinal pakete göre dondurulan hesapların büyük kısmı aktif hâle döner; kendi oranını izle
- Süre bitmeden önceden haber vererek otomatik yeniden başlat
- Veri ve ayarları koru

**Paket düşürme**
- Tam iptal yerine daha düşük bir paket öner
- Neyi koruyacağını ve neyi kaybedeceğini göster
- "Paketini ihtiyacına göre ayarla" diye sun, "düşür" diye değil
- Hazır olduğunda geri yükselmeyi kolay tut

**Özellik açma / süre uzatma**
- Henüz denemediği bir ücretli özelliği aç
- Üst paketin denemesini uzat
- En iyi "yeterince değer görmüyorum" nedeninde çalışır

**Birebir iletişim**
- Yüksek değerli hesaplar için (MRR'ye göre en üstteki %10-20)
- Müşteri başarısı ekibine görüşme için aktar; ama iptal talebini bekletme
- Küçük şirketlerde kurucudan kişisel e-posta

### Üç kitleden örnekler

- **SaaS / abonelik:** Ön muhasebe aracında "çok pahalı" diyen serbest çalışana önce 3 ay %25 indirim, reddederse yalnız e-Arşiv faturayı kapsayan temel pakete geçiş önerilir. Yalnız yaz sezonunda çalışan bir pansiyonun "geçici ihtiyaç" cevabına dondurma gösterilir.
- **Mobil uygulama:** Spor uygulamasında "yaz tatilindeyim" diyen kullanıcıya Google Play'in yerleşik dondurma seçeneği; App Store'da ise iptal mağazanın ekranında olduğu için uygulama içinde, otomatik yenilemeyi kapatmış kullanıcıya elde tutma teklifi.
- **E-ticaret:** Kahve veya mama abonelik kutusunda "çok birikti" diyen müşteriye iptal yerine teslimat aralığını iki aya çıkarma veya bir teslimatı atlama seçeneği. Kutu aboneliklerinde en güçlü kurtarma çoğu zaman indirim değil, sıklık ayarıdır.

### İptal akışı ekranı

Aşağıdaki şablon "sen" hitabıyla yazıldı. Marka "siz" diyorsa bütün akışı siz'e çevir, karıştırma.

```
┌─────────────────────────────────────┐
│  Ayrılmadan önce kısa bir soru      │
│                                     │
│  İptal etmenin ana nedeni ne?       │
│  (İsteğe bağlı)                     │
│                                     │
│  ○ Çok pahalı                       │
│  ○ Yeterince kullanmıyorum          │
│  ○ İhtiyacım olan bir özellik yok   │
│  ○ Başka bir araca geçiyorum        │
│  ○ Teknik sorunlar                  │
│  ○ Şimdilik ihtiyacım yok           │
│  ○ Diğer: [____________]            │
│                                     │
│  [İptale devam et]                  │
│  [Vazgeçtim, aboneliğim sürsün]     │
└─────────────────────────────────────┘
         ↓ ("Çok pahalı" seçildi)
┌─────────────────────────────────────┐
│  Sana bir önerimiz var              │
│                                     │
│  ┌───────────────────────────────┐  │
│  │  3 ay boyunca %25 indirim     │  │
│  │  Ayda X TL tasarruf           │  │
│  │  Sonra normal fiyat: Y TL/ay  │  │
│  │                               │  │
│  │  [Teklifi kabul et]           │  │
│  └───────────────────────────────┘  │
│                                     │
│  Ya da Temel pakete geç: Z TL/ay →  │
│                                     │
│  [Hayır, iptale devam et]           │
└─────────────────────────────────────┘
```

**Ekran ilkeleri:**
- "İptale devam et" her zaman görünür ve teklifle aynı ağırlıkta olsun (karanlık kalıp yok)
- Bir ana teklif + bir yedek; seçenek duvarı kurma
- Soyut yüzde yerine TL tasarrufu göster
- Mümkünse müşterinin adını ve hesap verisini kullan
- Mobil uyumlu olsun (iptallerin önemli kısmı telefondan yapılır)

Sektöre, fatura dönemine ve segmente göre ayrıntılı iptal akışı kalıpları ve iptal sonrası deneyim için bkz. [references/iptal-akisi-kaliplari.md](references/iptal-akisi-kaliplari.md).

---

## Churn tahmini ve önleyici elde tutma

En iyi kurtarma, müşteri "İptal"e tıklamadan önce gerçekleşir.

### Risk sinyalleri

Şu öncü göstergeleri izle:

| Sinyal | Risk düzeyi | Zaman aralığı |
|--------|-----------|-----------|
| Giriş sıklığı yarıdan fazla düştü | Yüksek | İptalden 2-4 hafta önce |
| Ana özellik kullanımı durdu | Yüksek | İptalden 1-3 hafta önce |
| Destek talepleri arttı, sonra kesildi | Yüksek | İptalden 1-2 hafta önce |
| E-posta açılma oranı düştü | Orta | İptalden 2-6 hafta önce |
| Fatura / abonelik sayfası ziyaretleri arttı | Yüksek | İptalden günler önce |
| Ekip koltukları azaltıldı | Yüksek | İptalden 1-2 hafta önce |
| Veri dışa aktarımı başlatıldı | Kritik | İptalden günler önce |
| Bireysel tavsiye puanı 0-6 (kötüleyen) | Orta | İptalden 1-3 ay önce |
| Zam duyurusu sonrası fiyat sayfası ziyareti | Yüksek | Zamdan sonraki günler |

Zaman aralıkları orijinal paketteki genel gözlemlerdir; kendi ürününde doğrula.

### Sağlık puanı

Sinyalleri tek bir sağlık puanında (0-100) toplamak, hangi hesaba ne zaman dokunulacağını belirler. Her bileşeni aynı ölçeğe çevir, eksik sinyali "sağlıklı" sayma ve eşikleri gerçek yenileme ve churn sonuçlarıyla doğrulamadan işe koşma. Örnek model, eksik veri kuralı ve kademeler için bkz. [references/saglik-puani.md](references/saglik-puani.md).

### Önleyici müdahaleler

**Müşteri iptali düşünmeden önce:**

| Tetikleyici | Müdahale |
|---------|-------------|
| Kullanım 2 hafta boyunca yarıdan fazla düştü | "[Özellik]'i bir süredir kullanmadığını gördük. Yardım lazım mı?" iletisi |
| Plan limitine yaklaşıyor | Yükseltme hatırlatması (duvar değil; bkz. `pazarlama:odeme-duvari`) |
| 14 gündür giriş yok | Son yeniliklerle yeniden etkileşim iletisi |
| Kötüleyen puan (0-6) | 24 saat içinde kişisel takip |
| Destek talebi 48 saatten uzun çözülmedi | Üst seviyeye aktarma + önleyici durum bilgisi |
| Yıllık yenilemeye 30 gün var | Yıl boyunca alınan değerin özeti + yenileme onayı |
| Zam yaklaşıyor | Zamdan önce açık bildirim, gerekçe ve varsa yıllık plana geçiş seçeneği |

**Yıllık yenileme ve onay:** Belirli süreli bir aboneliğin tüketicinin onayı olmadan kendiliğinden aynı süre uzaması mevzuatta sınırlanmıştır; yıllık planı yenilemeden önce açık onay almak güvenli yoldur. Dijital aboneliklerde yenilemeden önce ayrıca bildirim gönderme yükümlülüğü yok; belirli süreli planda yükümlülük bildirim değil, süre bitmeden tüketicinin onayını almaktır. Zamda mevzuat asgari bir bildirim süresi koymuyor; güvenli yol artışı makul süre önce e-postayla bildirmek ve kabul etmeyene cezasız, kolay iptal sunmak. Aylık otomatik yenilenen planın "belirli süreli" mi "belirsiz süreli" mi sayılacağı hâlâ açık. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 7 ve 14, `references/teyit-gerekenler.md`. Hukuki tavsiye değildir.

**Bilgilendirme mi, ticari ileti mi?** Kullanıcıya e-posta, SMS veya bildirimle ulaşırken: Aboneliğin durumu, yenileme, tahsilat ve ödeme hatırlatması gibi iletiler bilgilendirme iletisidir. İçine indirim, kampanya veya başka bir ürünün tanıtımını koyarsan ticari iletiye dönüşür; önceden onay ve İYS kontrolü ister. "Kullanmıyorsun, sana %30 indirim" iletisi ticari iletidir. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`. Hukuki tavsiye değildir. Push bildirimiyle pazarlama için Apple ayrıca kullanıcının uygulama içinde açıkça izin vermesini istiyor (https://developer.apple.com/app-store/subscriptions/, İngilizce).

Etkileşim e-postası dizileri için `pazarlama:eposta-akislari`; SMS ve WhatsApp için `pazarlama:sms-ve-whatsapp`. Erken churn'ü önleyen aktivasyon için `pazarlama:ilk-kullanim`.

---

## İstemsiz churn: ödeme kurtarma

Ödeme alınamaması churn'ün kayda değer bir kısmını oluşturur ama kurtarılması en kolay kısmıdır: müşteri gitmek istememiştir, yalnız kartı geçmemiştir.

### Kurtarma katmanları

```
Önleme → Akıllı yeniden deneme → Hatırlatma iletileri → Ek süre → Askıya alma
```

### Önleme (ödeme düşmeden önce)

- **Kart son kullanma uyarısı:** Kartın süresi dolmadan 30, 15 ve 7 gün önce bilgilendirme iletisi
- **Yedek ödeme yöntemi:** İkinci kartı en iyi, ilk başarısız ödeme kurtarıldıktan sonra iste (müşteri sorunu yeni yaşamıştır)
- **Kart güncelleme hizmetleri:** Visa ve Mastercard'ın saklı kart bilgisini otomatik güncelleyen programları uluslararası altyapılarda yaygındır. Türkiye'deki sanal POS'unda veya ödeme kuruluşunda bu hizmetin olup olmadığını altyapına sor; varsayma.
- **Tahsilat öncesi bildirim:** Yıllık planlarda ve yüksek tutarlı aboneliklerde tahsilattan birkaç gün önce tutar ve tarihi bildir

### Türkiye'de ödeme neden reddedilir

Banka ve altyapı ret kodları kuruluşa göre değişir; aşağıdaki numarasız sınıflandırmayı kendi altyapının ret kodu listesine eşle:

| Ret türü | Türkiye'de sık örnekler | Strateji |
|-------------|----------|----------------|
| Geçici (yumuşak ret) | Kart limiti yetersiz, banka kartında bakiye yok, banka veya ağ zaman aşımı, genel "işlem onaylanmadı" | 7-10 gün içinde birkaç kez yeniden dene |
| Kalıcı (sert ret) | Kartın süresi dolmuş, kart kapatılmış, kayıp/çalıntı bildirilmiş | Yeniden deneme, yeni kart iste |
| Kullanıcının aksiyonu gerekli | Kart internet alışverişine kapalı, 3D Secure doğrulaması isteniyor veya başarısız, banka ek onay istiyor | Müşteriyi kart güncelleme / doğrulama sayfasına gönder |

Türkiye'ye özgü notlar:

- **Limit yetersizliği** kredi kartında çoğu zaman ekstre ödendikten sonra kendiliğinden düzelir. Bu yüzden yeniden denemeyi yaygın maaş ve ekstre ödeme dönemlerinden sonraya kaydırmak işe yarar; kendi başarılı tahsilat verine bakarak gününü seç.
- **İnternet alışverişine kapalı kart:** Birçok banka, kartın internetten veya yurt dışından kullanımını uygulamadan açıp kapatmaya izin verir. Yeniden denemek bu durumu çözmez; hatırlatma metninde "kartının internet alışverişine açık olduğunu bankacılık uygulamandan kontrol et" demek çözer.
- **3D Secure:** İlk ödeme genellikle bankanın SMS şifresiyle (3D Secure) alınır; sonraki tekrarlayan tahsilatlar altyapının kart saklama ürünüyle yapılır. Banka yeniden doğrulama isterse müşteriyi 3D Secure'lu kart güncelleme sayfasına yönlendir.

### Ödeme altyapısına göre

| Altyapı | Ödeme alınamayınca | Senin işin |
|----------|------------|------------|
| **iyzico Abonelik** | Abonelik ödenmemiş (`UNPAID`) durumuna geçer; yeniden deneme ve Checkout Form ile kart güncelleme işlemleri var | Otomatik bir deneme takvimi olup olmadığını teyit et; kart güncelleme bağlantısını hatırlatmaya koy |
| **PayTR Kart Saklama** | Tekrarlayan tahsilatı ve yeniden denemeyi senin sistemin tetikler; cevaptaki `try_again` yeniden denenip denenemeyeceğini söyler | Takvimi kendin kur; denenemiyorsa yeni kart iste |
| **App Store** | Apple aboneliği 60 gün kurtarmaya çalışır; ek süre (Billing Grace Period: 3, 16 veya 28 gün) açıksa kullanıcı erişimini korur | Ek süreyi aç, ödeme durumunu izle |
| **Google Play** | Önce ek süre (grace period, erişim sürer), sonra hesap bekletme (account hold, erişim kesilir); ikisi varsayılan açık | Uygulama açılışında In-App Messaging ile Play'deki düzeltme bağlantısını göster |

Param ve diğer sanal POS'larda yeniden deneme ve kart güncelleme özelliklerini altyapının kendi belgesinden kontrol et. Resmî kaynaklar (İngilizce): https://docs.iyzico.com/en/products/subscription/subscription-implementation/subscription-transactions , https://dev.paytr.com/en/direkt-api/kart-saklama-api/kayitli-kart-tekrarlayan-odeme , https://developer.apple.com/app-store/subscriptions/ , https://developer.android.com/google/play/billing/lifecycle/subscriptions . Kurulum ayrıntısı referans dosyasında.

### Yeniden deneme takvimi (kendi kurduğun sistemde)

- 1. deneme: Ödeme düştükten 24 saat sonra
- 2. deneme: 3. gün
- 3. deneme: 5. gün
- 4. deneme: 7. gün (hatırlatma iletisiyle birlikte)
- 4 denemeden sonra: Hesabı askıya al, yeniden başlatma yolunu açık tut

**İpucu:** Ödemenin daha önce başarılı olduğu gün ve saatte yeniden dene. Altyapı sert ret döndürdüyse (kart kapalı, süresi dolmuş) aynı kartı tekrar tekrar deneme; kart kuruluşlarının yeniden deneme sınırlarına takılabilirsin, sınırları altyapına sor.

### Ödeme hatırlatma dizisi

| İleti | Zaman | Ton | İçerik |
|-------|--------|------|---------|
| 1 | 0. gün (ret) | Dostça uyarı | "Ödemen alınamadı. Kartını güncelle." |
| 2 | 3. gün | Yardımcı hatırlatma | "Kısa bir hatırlatma: erişimin sürsün diye ödemeni güncelle." |
| 3 | 7. gün | Aciliyet | "Hesabın 3 gün sonra askıya alınacak. Şimdi güncelle." |
| 4 | 10. gün | Son uyarı | "Hesabını aktif tutmak için son hatırlatma." |

**İyi uygulamalar:**
- Doğrudan ödeme güncelleme sayfasına bağlantı ver (mümkünse giriş gerektirmeyen, güvenli ve süreli bir bağlantı)
- Neyi kaybedeceğini göster (verisi, ekibinin erişimi)
- Suçlama: "Ödemen alınamadı" de, "Ödeme yapmadın" deme
- Destek iletişim bilgisini ekle
- Sade metin e-posta, tasarımlı e-postadan genellikle iyi çalışır
- Bu iletiler bilgilendirme iletisidir; içine indirim kodu veya kampanya koyma, koyarsan ticari iletiye dönüşür (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`; hukuki tavsiye değildir)
- Türkiye'de ödeme hatırlatmasında SMS de yaygındır; kısa, bağlantılı ve gönderenin kimliği açık olsun (`pazarlama:sms-ve-whatsapp`)

Altyapıya göre kurulum, kurtarma kıyasları, Türkçe hatırlatma şablonları, ek süre yönetimi ve uygulama içi uyarılar için bkz. [references/basarisiz-odeme-kurtarma.md](references/basarisiz-odeme-kurtarma.md).

---

## Ölçüm

### Temel churn ölçütleri

| Ölçüt | Formül | Hedef |
|--------|---------|--------|
| Aylık churn oranı | Ay içinde ayrılan müşteri / ay başındaki müşteri | B2C'de %5'in, B2B'de %2'nin altı |
| Net gelir churn'ü | (Kaybedilen MRR - genişleme MRR'si) / başlangıç MRR'si | Negatif (genişleme kaybı aşıyor) |
| İptal akışı kurtarma oranı | Kurtarılan / toplam iptal oturumu | %25-35 |
| Teklif kabul oranı | Kabul edilen / gösterilen teklif | %15-25 |
| Dondurmadan dönüş oranı | Yeniden başlayan / toplam dondurulan | %60-80 |
| Ödeme kurtarma oranı | Kurtarılan / toplam başarısız ödeme | %50-60 |
| İptale kadar geçen süre | İlk churn sinyalinden iptale gün sayısı | Eğilimi izle |

Hedefler orijinal paketin kıyaslarıdır; kendi başlangıç çizgine göre yorumla. Türkiye'de zam dönemlerinde churn'ün sıçraması beklenir; zam öncesi ve sonrası ayları ayrı karşılaştır.

### Kohort analizi

Churn'ü şunlara göre ayır:
- **Edinme kanalı**: Hangi kanallar daha sadık müşteri getiriyor?
- **Plan**: Hangi plan daha çok kaybediyor?
- **Abonelik süresi**: İptaller en çok ne zaman oluyor? (30, 60, 90. gün?)
- **İptal nedeni**: Hangi nedenler artıyor?
- **Teklif türü**: Hangi teklif hangi segmentte çalışıyor?
- **Ödeme kanalı**: Web (iyzico/PayTR) ile App Store / Google Play aboneleri arasında fark var mı?

### İptal akışı A/B testleri

Bir seferde tek değişken test et:

| Test | Hipotez | Ölçüt |
|------|-----------|--------|
| İndirim oranı (%20 / %30) | Yüksek indirim daha çok kurtarır | Kurtarma oranı, yaşam boyu değere etkisi |
| Dondurma süresi (1 / 3 ay) | Uzun dondurma geri dönüşü artırır | Dondurmadan dönüş oranı |
| Anketin yeri (tekliften önce / sonra) | Önce anket, teklifi kişiselleştirir | Kurtarma oranı |
| Teklif sunumu (açılır pencere / tam sayfa) | Tam sayfa daha çok dikkat çeker | Kurtarma oranı |
| Metin tonu (anlayışlı / doğrudan) | Anlayışlı ton sürtünmeyi azaltır | Kurtarma oranı |

Hiçbir varyant "İptale devam et"i gizlemeyi veya adım eklemeyi test etmez; bu bir test değil, kural ihlalidir.

**Testi nasıl kurarsın:** İstatistiksel tasarım için `pazarlama:ab-testi`. PostHog iptal akışı deneylerine uygundur: özellik bayraklarıyla kullanıcıları sunucu tarafında farklı akışlara ayırır, huni analiziyle akışın her adımını (anket → teklif → kabul/ret → onay) izler. Kurulum: [PostHog entegrasyon rehberi](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/posthog.md) (İngilizce). Olay kurgusu için `pazarlama:analitik`.

---

## Sık yapılan hatalar

- **Hiç iptal akışı olmaması**: Anında iptal, kurtarılabilecek müşteriyi bırakır. Basit bir anket ve tek teklif bile orijinal pakete göre iptallerin %10-15'ini kurtarır.
- **İptali zor bulunur yapmak**: Gizli iptal düğmesi öfke ve kötü yorum doğurur; Türkiye'de iptal üye olunan yoldan zor olamaz (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`; hukuki tavsiye değildir).
- **Teklifi iptalin önüne duvar gibi koymak**: Teklifi kabul etmeden ilerlenemeyen akış, teklif değil engeldir.
- **Her nedene aynı teklif**: Toptan indirim "özellik eksik" veya "kullanmıyorum" nedenine çözüm değildir.
- **Çok derin indirim**: %50 ve üstü, "iptal et, indirimle dön" alışkanlığı kazandırır.
- **İstemsiz churn'ü görmezden gelmek**: Düzeltmesi en kolay kayıptır.
- **Ödeme hatırlatması göndermemek**: Ödeme sorunlarının hesapları sessizce kapatmasına izin vermek.
- **Ödeme hatırlatmasına kampanya eklemek**: Bilgilendirme iletisini onay gerektiren ticari iletiye çevirir.
- **Suçluluk yükleyen metin**: "Bizi gerçekten terk mi ediyorsun?" marka güvenini zedeler.
- **Kurtarılan müşterinin yaşam boyu değerini izlememek**: 30 gün sonra iptal eden müşteri aslında kurtarılmamıştır.
- **Çok uzun dondurma**: 3 aydan uzun dondurmalardan geri dönüş azdır. Sınır koy.
- **İptal sonrası yol olmaması**: Yeniden başlatmayı kolay tut; geri kazanım iletilerini önceden onay alınmışsa gönder.

---

## Araçlar

Uygulama için orijinal paketin araç listesi: [tools registry](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md) (İngilizce). Türkiye'deki ödeme, SMS ve e-posta servisleri: `tools/TURKIYE.md` ("Ödeme ve abonelik", "SMS ve WhatsApp", "E-posta ve pazarlama otomasyonu" bölümleri).

### Elde tutma platformları

| Araç | Uygun olduğu durum | Öne çıkan özellik |
|------|----------|-------------|
| **Churnkey** | Tam iptal akışı + ödeme kurtarma | Uyarlanabilir teklifler |
| **ProsperStack** | Analitikli iptal akışları | Gelişmiş kural motoru |
| **Raaft** | Basit iptal akışı kurucu | Kolay kurulum, erken aşama için |
| **Chargebee Retention** | Chargebee kullananlar | Doğrudan entegrasyon (eski adı Brightback) |

Bu platformlar ağırlıkla uluslararası faturalama altyapılarıyla (Stripe, Chargebee, Paddle gibi) entegre çalışır. iyzico veya PayTR kullanıyorsan entegrasyon listelerinde altyapının olup olmadığını kontrol et; yoksa iptal akışını kendi uygulamanda kurman gerekir. Yukarıdaki akış ve tablolar bunun için yeterlidir.

---

## Bu işe özel sorular

1. Aylık churn oranın ne, gönüllü ve istemsiz olarak ayrılabiliyor mu?
2. Bugün iptal nasıl yapılıyor, kayıt kaç adımdı, iptal kaç adım?
3. İptal nedenleri kayıtlı mı? En sık üç neden ne?
4. Ödemeyi kim alıyor (iyzico, PayTR, Param, App Store, Google Play)? Başarısız ödemede bugün ne oluyor?
5. Dondurma ve paket düşürme seçeneğin var mı?
6. Abonelerin bilgilendirme dışı iletiler için İYS'de onay vermiş mi?
7. Marka sesi sen mi, siz mi?

---

## İlgili skill'ler

- **`pazarlama:pazarlama-mevzuati`**: İptal kolaylığı, otomatik yenileme, iade, bilgilendirme ve ticari ileti farkı, KVKK
- **`pazarlama:odeme-duvari`**: Uygulama içi yükseltme anları ve deneme bitişi ekranları
- **`pazarlama:fiyatlandirma`**: Plan yapısı, yıllık indirim, zam iletişimi
- **`pazarlama:ilk-kullanim`**: Erken churn'ü önleyen aktivasyon
- **`pazarlama:kayit-akisi`**: İptal akışını kıyaslayacağın kayıt akışı, kart saklama
- **`pazarlama:urun-pazarlama`**: İşletme bağlamı ve hitap kararı
- **`pazarlama:eposta-akislari`**: İptal sonrası geri kazanım ve ödeme hatırlatma e-postaları
- **`pazarlama:sms-ve-whatsapp`**: SMS ile ödeme hatırlatma
- **`pazarlama:musteri-arastirmasi`**: İptal nedenlerini görüşmelerle derinleştirmek
- **`pazarlama:analitik`**: Churn sinyali olaylarını kurmak
- **`pazarlama:ab-testi`**: İptal akışı varyasyonlarını test etmek

## Uyarlama notları

Evrensel bölümler (iki churn türü, iptal akışı yapısı, çıkış anketi, neden-teklif eşlemesi, teklif türleri, ekran ilkeleri, risk sinyalleri, sağlık puanı, önleyici müdahaleler, yeniden deneme ve hatırlatma dizisi, ölçütler, kohort, A/B testleri, sık hatalar) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu; ABD'deki click-to-cancel kuralı yerine Türk abonelik mevzuatının iptal kolaylığı kuralı, iptal teklifinin engel olamayacağı, yıllık planda iade ve yenileme onayı ile bilgilendirme/ticari ileti ayrımı `pazarlama:pazarlama-mevzuati` bağlantısıyla eklendi; uygulama içi aboneliklerde iptal, Apple ek süre ve 60 günlük kurtarma, Google Play ek süre, hesap bekletme ve dondurma resmî belgelere dayanarak eklendi; Stripe/Chargebee/Recurly/Braintree ağırlıklı ödeme altyapısı bölümü iyzico Abonelik ve PayTR Kart Saklama (resmî belgelerle), Türkiye'ye özgü ret nedenleri (limit, internete kapalı kart, 3D Secure) ile değiştirildi, Stripe ve Paddle yurt dışı satış için referansta tutuldu; anket ve teklif tablosuna "fiyat arttı" nedeni, üç kitleden örnekler eklendi; dolar tutarları ve ABD kıyasları oranlara ve "kendi başlangıç çizgin" notuna çevrildi; orijinalin CLI araç tablosu çıkarıldı (araç listesi bağlantısı korundu); referans dosyaları Türkçe adlarla uyarlandı; `evals/` taşınmadı.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — churn-prevention v2.0.7 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
