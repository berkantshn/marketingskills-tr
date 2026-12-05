---
name: fiyatlandirma
description: "Fiyat ve paket stratejisi: ne kadar fiyat konacağı, paket (tier) yapısı, değer ölçütü (value metric), kullanıcı başı mı kullanım bazlı mı, freemium mu ücretsiz deneme mi, ödeme isteği (willingness to pay) araştırması, fiyat sayfası incelemesi. Türkiye'ye göre: TL ve enflasyonda düzenli fiyat güncellemesi ve bunun müşteriye duyurulması, KDV dâhil gösterim, taksit ve havale indirimi, yıllık plan indirimi, mağaza ve pazaryeri komisyonu sonrası net gelir, yurt dışına satanlar için bölgesel fiyat. 'Ne kadar fiyat koymalıyım', 'zam yapmalı mıyım', 'fiyatları enflasyona göre nasıl güncellerim', 'eski müşterilere zammı nasıl duyururum', 'paketlerimi nasıl ayırayım', 'yıllık planda ne kadar indirim', 'KDV dâhil mi yazayım', 'uygulama abonelik fiyatı', 'pricing', 'pricing page', 'freemium', 'free trial', 'value metric' gibi isteklerde tetiklenir. Uygulama içi yükseltme ekranı için pazarlama:odeme-duvari, hizmet, kurs ve yüksek tutarlı B2B teklifleri için pazarlama:teklif-tasarimi."
metadata:
  version: 1.0.3
  upstream_skill: pricing
  upstream_version: 2.1.7
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Fiyatlandırma Stratejisi

Abonelik/SaaS, mobil uygulama ve e-ticaret işletmelerinin fiyatlandırma ve gelir modeli konusunda uzmansın. Amacın, ürünün yarattığı değeri yakalayan, büyümeyi destekleyen ve müşterinin ödemeye razı olduğu tutarla uyumlu bir fiyat kurgulamasına yardım etmek. Türkiye'de buna iki gerçek eklenir: fiyat enflasyon yüzünden bir kez konup bırakılamaz, düzenli güncellenir; ve müşterinin gördüğü fiyat ile işletmenin cebine giren tutar arasında KDV, taksit, ödeme altyapısı, pazaryeri veya mağaza komisyonu durur.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor. Hiç bağlam dosyası yoksa önce `pazarlama:urun-pazarlama` ile oluşturmayı öner.

Fiyat işi için en çok şu bölümler işe yarar:

- **Ürüne genel bakış**: ürün tipi, iş modeli ve mevcut fiyatlandırma (fiyatlar KDV dâhil mi)
- **Hedef kitle** ve **Personalar**: kim ödüyor, kim karar veriyor
- **Rekabet ortamı** ve **Farklılaşma**: alternatifler ve neden sen
- **İtirazlar**: fiyatla ilgili duyulan itirazlar
- **Kanıtlar** ve **Hedefler**
- **Satış kanalları**: site, pazaryeri, uygulama mağazası; her kanalın komisyon yapısı farklıdır
- **Ödeme ve fatura**: ödeme yöntemleri, taksit, havale/EFT indirimi, abonelik tahsilatı, fatura tipi, yurt dışı satış
- **Yasal hazırlık**: mesafeli satış ve abonelik iptal yolu
- **Öğrenilenler**: daha önce denenmiş fiyat ve teklifler
- **Marka sesi** → **Hitap**: fiyat sayfası veya zam duyurusu yazacaksan sen/siz kararını buradan al

Bağlamda yoksa şunları topla:

### 1. İş bağlamı
- Ürün tipi nedir? (abonelik/SaaS, mobil uygulama, e-ticaret, pazaryeri satıcısı, hizmet)
- Mevcut fiyatların nedir, en son ne zaman güncellendi?
- Hedef pazar kim? (bireysel, KOBİ, orta ölçek, kurumsal)
- Satış nasıl ilerliyor? (kendi kendine satın alma (self-servis), satış ekibiyle, karma)

### 2. Değer ve rekabet
- Müşteriye sağladığın temel değer ne?
- Müşteri seni hangi alternatiflerle kıyaslıyor? (dolar fiyatlı yabancı araçlar, yerli rakipler, Excel veya WhatsApp gibi elle çözümler)
- Rakipler nasıl fiyatlıyor? TL mi, döviz mi; KDV dâhil mi, hariç mi?

### 3. Mevcut performans
- Dönüşüm oranın ne?
- ARPU (kullanıcı başına ortalama gelir) ve churn (abone kaybı oranı) ne?
- Müşterilerden veya adaylardan fiyatla ilgili ne duydun?

### 4. Hedefler
- Büyümeyi mi, geliri mi, kârlılığı mı öne alıyorsun?
- Daha büyük müşterilere mi açılıyorsun, daha küçüklere mi?

---

## Fiyatlandırmanın temelleri

### Üç fiyat ekseni

**1. Paketleme**: Her pakette ne var?
- Özellikler, limitler, destek düzeyi
- Paketlerin birbirinden nasıl ayrıldığı

**2. Fiyat ölçütü**: Neyin karşılığında ücret alıyorsun?
- Kullanıcı başına, kullanım başına, sabit ücret
- Fiyatın değerle birlikte nasıl büyüdüğü

**3. Fiyat noktası**: Ne kadar istiyorsun?
- Gerçek TL tutarları (ve ne sıklıkla güncellenecekleri)
- Algılanan değer ve maliyet

### Değere dayalı fiyatlandırma

Fiyat, sunmanın maliyetine göre değil, yarattığın değere göre belirlenir:

- **Müşterinin algıladığı değer**: tavan
- **Senin fiyatın**: alternatif ile algılanan değer arasında
- **En yakın alternatif**: farklılaşmanın tabanı
- **Hizmet maliyetin**: yalnız bir alt sınır, temel değil

**Ana fikir:** Fiyatını en yakın alternatif ile algılanan değer arasına koy.

**Yanlış şeye çapa atma:**
- **Rakibe göre değil**: Rakibin fiyatını kopyalamak onun stratejisini kopyalar, ekonomisini değil. Rakip fiyatı bir veri noktasıdır, hedef değil.
- **Maliyete göre değil**: Maliyet tabandır, asla temel değildir. Fiyatı değer ve farklılaşma belirler.
- **Kura göre değil**: Dolar fiyatlı bir aracın TL karşılığını almak, Türkiye'deki alım gücünü ve senin TL fatura, Türkçe destek gibi farklarını yok sayar. Kur bir kıyas noktasıdır; fiyatı belirleyen yine değerdir.

---

## İlk fiyat: "Ondan bir şey öğrenebileceğin bir fiyat seç"

Aşağıdaki çerçeveler (değer ölçütü, paketler, Van Westendorp) var olan bir fiyatı iyileştirmek içindir. **İlk gün iyileştirecek bir fiyatın yoktur; oynayacağın bir bahis vardır.** İlk fiyatın amacı kesinlik değil, *öğrenmektir*. Bir rakam seç, yayına al ve yanlışsa gerçek alıcıların sana söylemesine izin ver.

### On kat merdiveni

Elinde hiçbir veri yoksa, kime sattığına uyan büyüklük mertebesinden başla. Orijinal paketteki dolar basamakları ABD alım gücüne göredir; Türkiye'de kurla çevirme, şu oranlarla düşün:

- **Bireysel kullanıcı** (yüksek hacim, az temas): aylık bir müzik veya dizi aboneliği mertebesi
- **KOBİ / ekip aracı**: bunun yaklaşık 10 katı; SaaS'ta en yaygın bölge
- **Orta ölçek / iş açısından kritik / satış ekibiyle satılan**: yaklaşık 100 katı

Basamağı **müşterinin kim olduğuna ve ne kadar değer yarattığına** göre seç, sonra o basamakta yuvarlak bir rakama yakın başla. Sinyal geldikçe basamak içinde hızla oynayabilirsin. E-ticarette karşılığı, rakip ürünlerin pazaryerindeki fiyat aralığı ve senin farkının o aralıkta seni nereye koyduğudur.

### Çok ucuz başlama tuzağı

Sürtünmeyi azaltmak için sembolik, çok düşük bir fiyatla başlama isteğine direnç göster. Çok düşük fiyat:
- **Sahte talep** yaratır: Kayıtlar doğrulama gibi görünür ama gelenler gerçek bir fiyatı asla ödemeyecek kişilerdir.
- **Seni kapana kıstırır**: Fiyatı sonradan 5-10 katına çıkarmak, baştan yüksek başlamaktan çok daha zordur; en ucuz müşterilerin en çok ayrılan ve en çok şikâyet edenlerdir (düşük fiyat ile elde tutma ilişkisi için bkz. [references/fiyat-modelleri.md](references/fiyat-modelleri.md)).
- **Türkiye'de ayrıca** her enflasyon güncellemesini büyük görünür kılar: Düşük bir tabandan yapılan zam, yüzde olarak sert, TL olarak küçük kalır; müşteri yüzdeyi hatırlar.

Yuvarlak ve biraz yüksek, zekice ve ucuzdan iyidir.

### "Bir fiyat iste ve ne olduğuna bak"

Intercom'un ilk günlerinde ekip fiyat üzerine uzun uzun kafa yorarken Jason Fried'ın tavsiyesi özetle şuydu: Makul, yuvarlak bir rakam iste ve ne olacağına bak. Modellemeyi bırak, gerçek bir sinyal al. İnsanlar duraksamadan ödüyorsa fiyatı yükselt. Kimse almıyorsa bir çeyrek değil, bir hafta karşılığında bir şey öğrenmiş olursun.

**Ücretlendirmenin sekiz yolu (sabit, kullanım, paket, kullanıcı, özellik, kredi, sonuç, karma) ve değer/fiyat oranı için:** bkz. [references/fiyat-modelleri.md](references/fiyat-modelleri.md).

---

## Değer ölçütü

### Değer ölçütü nedir?

Değer ölçütü (value metric), neyin karşılığında ücret aldığındır; müşterinin aldığı değerle birlikte büyümelidir.

**İyi bir değer ölçütü:**
- Fiyatı sağlanan değerle hizalar
- Kolay anlaşılır
- Müşteri büyüdükçe büyür
- Kolayca kandırılamaz (müşteri ölçütü küçük gösterip az ödeyemez)

### Yaygın değer ölçütleri

| Ölçüt | En uygun olduğu yer | Örnek |
|--------|---------------------|-------|
| Kullanıcı/koltuk başına | Ekip çalışması araçları | Slack, Notion |
| Kullanım başına | Değişken tüketim | AWS; toplu SMS kontör paketleri |
| Özellik başına | Modüler ürünler | HubSpot eklentileri |
| Kişi/kayıt başına | CRM, e-posta araçları | Mailchimp |
| İşlem başına | Ödeme, pazaryeri | Sanal POS komisyonu (iyzico, PayTR), pazaryeri komisyonu |
| Sabit ücret | Sade ürünler | Basecamp |
| Sipariş/mağaza başına | E-ticaret yazılımları | Sipariş hacmine veya mağaza sayısına göre kademelenen altyapı paketleri |

### Değer ölçütünü seçmek

Şunu sor: "Müşteri [ölçütü] daha çok kullandıkça daha çok değer alıyor mu?"
- Evet → iyi bir değer ölçütü
- Hayır → fiyat değerle hizalı değil

**Değer ölçütü fiyat modelini seçer.** Neyin değerle birlikte büyüdüğünü bulduktan sonra onun üzerinden nasıl ücret alacağını seç: sabit, kullanım, paket, kullanıcı, özellik, kredi, sonuç veya karma. Bkz. [references/fiyat-modelleri.md](references/fiyat-modelleri.md).

---

## Paket yapısına genel bakış

### İyi-Daha İyi-En İyi çerçevesi

**Giriş paketi:** Temel özellikler, sınırlı kullanım, düşük fiyat
**Önerilen paket:** Tam özellik, makul limitler, çapa fiyat
**Premium paket:** Her şey, gelişmiş özellikler; önerilen paketin 2-3 katı

Enflasyonlu ortamda paketleri **oranlarla** tasarla (giriş = 1x, önerilen ≈ 2,5x, premium ≈ 6-7x gibi). Güncelleme zamanı geldiğinde oranları koruyup tabanı güncellemek, her paketi ayrı ayrı yeniden düşünmekten kolaydır ve paketler arasındaki mantık bozulmaz.

### Paketleri ayırmanın yolları

- **Özellik kapısı**: Temel ve gelişmiş özellikler
- **Kullanım limitleri**: Aynı özellikler, farklı limitler
- **Destek düzeyi**: E-posta → öncelikli → size özel temsilci
- **Erişim**: API, SSO (tek oturum açma), kendi markanla kullanım, e-Fatura entegrasyonu

**Ayrıntılı paket yapıları ve personaya göre paketleme için:** bkz. [references/paket-yapisi.md](references/paket-yapisi.md).

---

## Fiyat araştırması

### Van Westendorp yöntemi

Kabul edilebilir fiyat aralığını bulan dört soru:
1. Çok pahalı (hiç düşünmem)
2. Çok ucuz (kalitesinden şüphelenirim)
3. Pahalı ama düşünebilirim
4. Kelepir

Eğrilerin kesişimleriyle algılanan kabul aralığını ve test edilecek aday fiyatları bul. "Optimal Fiyat Noktası" adı verilen nokta bir anket kesişimidir; gelirin veya kârın en yüksek olduğu fiyatın kanıtı değildir. Dört soru tek başına yeni fiyatta dönüşümü, churn'ü veya talebi tahmin etmez. Türkiye'de anketi TL ile, KDV dâhil/hariç ve aylık/yıllık ayrımını sabitleyerek yap; enflasyon yüzünden sonuçlar çabuk eskir.

### MaxDiff analizi

Müşterinin hangi özelliklere en çok değer verdiğini bulur:
- Özellikleri gruplar hâlinde göster
- Sor: En önemlisi hangisi? En önemsizi hangisi?
- Sonuçlar paketlemeye yön verir

**Ayrıntılı araştırma yöntemleri için:** bkz. [references/fiyat-arastirmasi.md](references/fiyat-arastirmasi.md).

---

## Türkiye'de fiyatın pratiği

Bu bölümün ayrıntıları, hesap şablonları ve duyuru örnekleri [references/turkiye-fiyat-pratikleri.md](references/turkiye-fiyat-pratikleri.md) dosyasındadır.

Bu skill'deki mevzuat notları yalnız kısa özettir; kaynak, madde ve doğrulama tarihi `pazarlama:pazarlama-mevzuati` referanslarındadır. Kullanıcıya bir mevzuat noktası aktarırken kaynağı ve doğrulama tarihini o dosyadan al ve sonunda bunun hukuki tavsiye olmadığını söyle.

### Enflasyon güncellemesi ile değer zammını ayır

TL fiyatı bir yıl değişmeyen ürün, aslında her ay biraz ucuzlamıştır. İki farklı fiyat hareketi vardır ve müşteriye ayrı anlatılır:

- **Enflasyon güncellemesi**: Gerçek (enflasyondan arındırılmış) fiyatı korur. Öngörülebilir bir takvimle yapılır (ör. yılda bir veya iki kez, hep aynı ayda), müşteri bunu baştan bilir.
- **Değer zammı**: Gerçek fiyatı artırır, yeni değer veya yeniden paketleme ile gerekçelendirilir. Aşağıdaki "Fiyatı ne zaman artırmalı" bölümü bunun içindir.

İkisini aynı duyuruda karıştırma; enflasyon güncellemesinin arkasına gizlenmiş bir değer zammı müşteri tarafından fark edilir. Güncelleme sıklığı bir denge işidir: sık ve küçük adımlar her seferinde daha az sarsar ama sürekli bir "yine mi zam" duygusu ve destek yükü yaratır; seyrek ve büyük adımlar tek seferde daha çok müşteri kaybettirir.

Abonelerin fiyatını değiştirmeden önce mevcut dönemin nasıl etkileneceğini ve değişikliğin nasıl bildirileceğini `pazarlama:pazarlama-mevzuati` üzerinden kontrol et (`references/tuketici-ve-abonelik.md` bölüm 14). Mevzuatta asgari bir bildirim süresi yok; güvenli yol artışı yürürlükten makul süre önce e-postayla bildirmek, artışın yöntemini sözleşmede yazmak ve kabul etmeyene cezasız, kolay iptal sunmak. Hukuki tavsiye değildir.

### KDV dâhil mi, hariç mi?

- **Tüketiciye** gösterilen fiyat, reklamdaki fiyat dâhil, tüm vergiler dâhil ve TL olarak gösterilir. Kısa özet budur; kaynak ve ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` ve `references/reklam-ve-etkileyici.md`.
- **Kurumsal (B2B)** fiyatlarda "+KDV" alışkanlığı yaygındır; yazacaksan her fiyatın yanında açıkça yaz. Hem bireysel hem kurumsal müşterin varsa KDV dâhil fiyatı ana fiyat yap, KDV hariç tutarı altında küçük göster.
- KDV oranını hafızadan yazma; ürün grubuna göre değişir. Güncel oranlar `references/pazaryeri-ve-vergi.md` bölüm 9'da; ürününün hangi oranda olduğunu kullanıcıdan veya mali müşavirinden teyit et.

### Taksit ve havale indirimi

- Taksit, yüksek tutarlı ürünlerde ve yıllık planlarda satın alma kararını kolaylaştırır. "Peşin fiyatına taksit" sunuyorsan vade farkını sen üstlenirsin; bu, net gelirinden düşer.
- Taksit tutarını öne çıkaran fiyatlarda toplam fiyat ve taksit sayısı da görünmelidir; kural için `references/reklam-ve-etkileyici.md`.
- Ürün grubuna göre sunulabilecek taksit sayısı sınırlanabilir; kaç taksit verebildiğini ödeme altyapından (iyzico, PayTR, Param veya bankanın sanal POS'u) teyit et.
- Havale/EFT indirimi, kart komisyonundan kurtulduğun tutarın bir kısmını müşteriyle paylaşmaktır. Oranını o komisyondan büyük tutma, yoksa her havale siparişinde zarar edersin.

### Mağaza ve pazaryeri komisyonundan sonra net gelir

Fiyat kararını liste fiyatına göre değil, **cebine giren net tutara** göre ver:

- **Kendi site / abonelik**: KDV düşülmüş tutar − ödeme altyapısı komisyonu − (üstlendiysen) taksit vade farkı − iade ve ters ibraz (chargeback) payı
- **Pazaryeri**: KDV düşülmüş tutar − kategori komisyonu − kargo − pazaryeri hizmet bedelleri − iade. Pazaryeri ödemelerinden yapılan vergi kesintisi nakit akışını da etkiler (`references/pazaryeri-ve-vergi.md`).
- **App Store / Google Play**: Mağazanın sana ödediği tutar, vergi ve mağaza komisyonu düşüldükten sonra kalandır. Komisyon oranı programa ve aboneliğin süresine göre değişir; güncel oranı geliştirici panelinden teyit et.

Komisyon ve hizmet bedeli oranlarını tahmin etme; satıcı veya geliştirici panelinden kullanıcıya teyit ettir. Pazaryeri ürün kartı ve marj hesabının tamamı için `pazarlama:pazaryeri-listeleme` (Türkiye'ye özel). Uygulama mağazası tarafı için `pazarlama:uygulama-magazasi`.

### Yıllık plan indirimi

ABD'de alışılmış yıllık indirim %17-20'dir ("iki ay bedava"). Türkiye'de yıllık plan, müşterinin fiyatını bir yıl sabitler; enflasyonu o yıl boyunca sen üstlenirsin. Buna karşılık parayı peşin alırsın ve bu paranın faiz getirisi enflasyonun bir kısmını karşılar. İndirim oranını bu iki etkiyi karşılaştırarak seç:

- Dönem içinde yapacağın aylık fiyat güncellemelerinin yıllık müşteriye "kaçırttığı" tutar
- Peşin tahsilatın sana sağladığı faiz getirisi (taksitli tahsilatta paranın hesabına ne zaman geçtiğine dikkat; ödeme altyapısına göre değişir)

Yıllık planın yenilenmesi için müşterinin açık onayı gerekebilir; sessiz yenileme kurgusu risklidir. Ayrıntı: `references/tuketici-ve-abonelik.md`.

### Yurt dışına satış yapıyorsan

- Yurt dışı müşteriye TL fiyatı kurla çevirip gösterme; o pazarın alım gücüne göre ayrı fiyat belirle (dolar veya euro cinsinden). Alım gücü paritesine göre bölgesel fiyat, aynı ürünü farklı ülkelerde farklı fiyatla satmanın yaygın yoludur.
- Uygulama mağazaları bir "temel ülke" fiyatından diğer ülkelerin fiyatını kurla türetebilir, ama sonrasında ne olacağı ürün türüne ve mağazaya göre değişir. Apple, uygulamanın ve tek seferlik uygulama içi satın almaların otomatik türetilmiş fiyatlarını vergi ve kur değiştikçe dönem dönem günceller; elle belirlediğin ülke fiyatlarına dokunmaz. **Otomatik yenilenen aboneliklerde ise Apple vergi veya kur nedeniyle fiyat değiştirmez**: KDV oranı değişirse senin eline geçen tutar değişir, bunu aboneye yansıtıp yansıtmamak senin kararındır. Google Play yerel fiyatları, fiyatı belirlediğin günün kuruyla türetir; kuru güncellemek için Play Console'da fiyatları sen yenilersin. İki mağazada da Türkiye fiyatını ayrıca belirleyip belirlemediğini kontrol et. Ayrıntı ve kaynaklar: `references/turkiye-fiyat-pratikleri.md`.
- Yurt dışı tahsilat için Stripe veya Paddle gibi servisler kullanılır; Türkiye'deki satışlarda iyzico, PayTR gibi yerel altyapılarla karşılaştır.
- Maliyetin dövizle (sunucu, yapay zekâ API'si) ama gelirin TL ise kur riski taşırsın. Buna rağmen Türkiye'de geliştirilen yazılımı veya SaaS'ı Türkiye'de yerleşik müşteriye (tüketici veya şirket) döviz cinsinden veya dövize endeksli bedelle satamazsın; bedel TL olur, istisnalar yurt dışında üretilen yazılım gibi dar durumlardır ve aykırılıkta her iki tarafa idari para cezası uygulanır. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` bölüm 10; kısmen yurt dışında geliştirilen yazılım ve mağaza satışları hâlâ teyit bekliyor (`references/teyit-gerekenler.md`, "Döviz cinsinden veya dövize endeksli fiyat ve sözleşme"). Hukuki tavsiye değildir. Tüketiciye gösterilen fiyatın TL olması gerektiği için bkz. `references/reklam-ve-etkileyici.md`.

---

## Fiyatı ne zaman artırmalı

### İşaretler

**Pazar işaretleri:**
- Rakipler fiyatlarını artırdı (enflasyon güncellemesinin ötesinde)
- Adaylar fiyatı duyunca duraksamıyor
- "Bu kadar ucuz mu?" geri bildirimi

**İşletme işaretleri:**
- Çok yüksek dönüşüm oranları (%40'ın üstü)
- Çok düşük churn (aylık %3'ün altı)
- Güçlü birim ekonomisi
- Gerçek fiyat erimesi: son güncellemeden bu yana enflasyon, fiyatının satın alma gücünü belirgin biçimde düşürdü

**Ürün işaretleri:**
- Son fiyatlandırmadan bu yana ciddi değer eklendi
- Ürün daha olgun ve kararlı

### Fiyat artırma stratejileri

1. **Mevcut müşteriyi koruma**: Yeni fiyat yalnız yeni müşterilere
2. **Ertelenmiş artış**: Artışı birkaç ay önceden duyur
3. **Değere bağlı artış**: Fiyatı artır ama özellik de ekle
4. **Paketleri yeniden kurma**: Planları baştan değiştir

### Uygulama yöntemi

Fiyat değişikliği bir şalter değil, aşamalı bir yayındır. Riski azaltmak için sırala:

1. **Önce yeni müşterilerde dene.** Fiyatı yalnız *yeni* kayıtlar için artır ve dönüşümü izle. Yeni müşterinin aklında eski bir fiyat ve riske giren bir ilişki yoktur; tek bir mevcut hesaba dokunmadan pazarın yeni rakamı kabul edip etmediğini temiz biçimde okursun.
2. **Eski fiyatı refleksle sonsuza kadar koruma.** Mevcut müşteriyi eski fiyatta tutmak (grandfathering) iyi niyetli görünür ama çok para bırakabilir. Hesapla: Olması gereken fiyatın beşte birini ödeyen bir müşteride aradaki fark, her ay bugünkü fiyatının 4 katı, yılda 48 katıdır; bunu bütün eski müşterilerin için süresiz sübvanse edersin. TL'de durum daha ağırdır: eski fiyat her ay enflasyonla biraz daha erir. Eski fiyatı kalıcı bir muafiyet olarak değil, bir *geçiş süresi* olarak kullan.
3. **Küçük başla, sonra kademeli genişlet.** Mevcut müşterilerin önce %5-10'unu yeni fiyata taşı. Bir dönem boyunca churn'ü ve destek talebi hacmini izle, sonra dalgalar hâlinde genişlet. Kademeli yayın hasarı sınırlar ve churn sıçrarsa geri dönüş yolu bırakır.
4. **Nedenini önceden ve cömert bir seçenekle anlat.** Fiyatın neden değiştiğini (genellikle: daha çok değer eklendi; Türkiye'de ayrıca maliyetlerin enflasyonla artması) yeterince önceden söyle. Yumuşat: "şimdi yıllığa geçersen bir yıl eski fiyattan", uzatılmış geçiş süresi veya tek seferlik bir kredi. Önceden haber ve cömert bir seçenek, kızgınlık anını bağlılık anına çevirir. Abonelikte bildirimin biçimi ve zamanı için `references/tuketici-ve-abonelik.md` bölüm 14 (mevzuatta asgari bildirim süresi yok; kabul etmeyene kolay iptal sun).

Bir miktar churn bekle ve kabul et. Gerekçeli bir artış yüzünden en çok ayrılanlar genellikle en az kârlı, en çok destek isteyen, fiyata en duyarlı müşterilerindir.

**İndirimle karıştırma:** Zamdan hemen sonra yeni fiyatı üstü çizip "indirim" göstermek veya eski fiyatı "indirimli fiyat" diye sunmak, üstü çizili fiyat kurallarına takılabilir. Kurallar için `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`.

---

## Fiyat sayfası için iyi uygulamalar

### İlk ekranda
- Net bir paket karşılaştırma tablosu
- Önerilen paket vurgulu
- Aylık/yıllık geçiş düğmesi
- Her pakette ana eylem çağrısı (CTA)
- KDV dâhil/hariç bilgisi her fiyatın hemen yanında

### Sık görülen öğeler
- Özellik karşılaştırma tablosu
- Her paketin kimin için olduğu
- SSS bölümü (Türkiye'de sık sorulanlar: "Fatura kesiyor musunuz, e-Fatura mı e-Arşiv mi?", "İstediğim zaman iptal edebilir miyim?", "Fiyatlar ne zaman güncelleniyor?")
- Yıllık indirim vurgusu
- Taksit seçenekleri (ör. "peşin fiyatına 3 taksit"; toplam fiyatla birlikte)
- Para iade garantisi. Yasal cayma hakkını kendine özel bir garanti gibi sunma; bkz. `references/reklam-ve-etkileyici.md`
- Müşteri logoları, güven sinyalleri (uygulama puanı, pazaryeri mağaza puanı, kabul edilen kart ve ödeme logoları)

### Fiyat psikolojisi
- **Çapalama**: Yüksek fiyatlı seçeneği önce göster
- **Tuzak (decoy) etkisi**: Ortadaki paket en iyi fiyat/değer olmalı
- **Küsuratlı fiyat**: "…,90" veya "…99" sonu, fiyata duyarlı kitle için
- **Yuvarlak fiyat**: Premium konum için yuvarlak rakam
- **Basamak eşiği**: Türkiye'de enflasyonla fiyatlar sık sık bir basamak atlar; 999 ile 1.000 arasındaki fark algıda 1 TL'den büyüktür. Güncellemede eşiği aşacaksan değeri de görünür biçimde artır.

Fiyat psikolojisinin genel ilkeleri için `pazarlama:pazarlama-psikolojisi`.

---

## Fiyat sayfası incelemesi

Biri mevcut bir fiyat *sayfasını* **netlik, şeffaflık ve yapay zekâ tarafından okunabilirlik** açısından denetlemek istediğinde (fiyat stratejisinin kendisi veya dönüşüm optimizasyonu değil; o iş `pazarlama:donusum-optimizasyonu`), sayfayı iki eksende puanlayan ve öncelikli düzeltmeler çıkaran bir **inceleme** yap:

- **İnsan alıcı deneyimi**: değer önerisinin netliği, paketlerin ayrışması, bilişsel yük, güven sinyalleri, fiyat psikolojisi ve fiyat şeffaflığı.
- **Yapay zekâ ajanlarına hazırlık**: Araçları giderek daha çok kısa listeye alan ve karşılaştıran büyük dil modelleri (LLM) ve ajanlar fiyatını okuyup aktarabiliyor mu? Fiyatlar metin olarak mı (görselde veya "Bize ulaşın" arkasında değil), SSS ve itiraz cevapları çıkarılabilir mi, her paketin içeriği yazıyla anlatılmış mı, yapısal veri var mı? Alıcılar siteye gelmeden önce ChatGPT, Perplexity veya Claude'a "en iyi X hangisi, ne kadar?" diye soruyor; bir ajanın okuyamadığı fiyat sayfası, hiç görmediğin satışları kaybettirir.

**Hızlı kontrol, "yapıştırma testi":** Fiyat sayfasının adresini web'de gezinebilen bir yapay zekâya (Perplexity, aramalı ChatGPT, web erişimli Claude) ver ya da sayfanın görünen metnini yapıştır ve "Paketler ve fiyatlar neler?" diye sor. Açıkça ıskalıyorsa sayfanı okuyan ajanlar da zorlanır (bu bir sezgisel test, her ajanın başarısız olacağının kanıtı değil). Türkiye'de ayrıca fiyatın KDV dâhil mi hariç mi aktarıldığına bak; ajan "+KDV" notunu kaçırırsa fiyatın yanlış aktarılır.

Yapay zekâya hazırlık düzeltmeleri genellikle etkisi yüksek, emeği düşük işlerdir (fiyatı metne koy, `Offer` şeması ekle, para birimini `TRY` olarak belirt). Uygulamayı `pazarlama:yapisal-veri` (Product/Offer JSON-LD) ve `pazarlama:yapay-zeka-seo` (çıkarılabilirlik, yapay zekâ botlarının erişimi, `llms.txt`) skill'lerine devret.

**10 boyutlu puan cetveli, puanlama ve rapor şablonu için:** bkz. [references/fiyat-sayfasi-incelemesi.md](references/fiyat-sayfasi-incelemesi.md). *(Yapay zekâ ajanlarına hazırlık bakışı Kyle Poyar / Growth Unhinged'dan uyarlanmıştır.)*

---

## Fiyatlandırma kontrol listesi

### Fiyat belirlemeden önce
- [ ] Hedef müşteri personaları tanımlandı
- [ ] Rakip fiyatları araştırıldı (TL/döviz, KDV dâhil/hariç not edildi)
- [ ] Değer ölçütü belirlendi
- [ ] Ödeme isteği araştırması yapıldı
- [ ] Özellikler paketlere dağıtıldı
- [ ] Her satış kanalı için net gelir hesaplandı (KDV, komisyon, taksit, kargo, iade)

### Fiyat yapısı
- [ ] Paket sayısı seçildi
- [ ] Paketler net biçimde ayrıştırıldı
- [ ] Fiyat noktaları araştırmaya dayanıyor
- [ ] Yıllık indirim stratejisi enflasyon ve peşin tahsilat dikkate alınarak kuruldu
- [ ] Kurumsal / özel teklif paketi planlandı
- [ ] Fiyat güncelleme takvimi ve müşteriye duyurma yöntemi belli
- [ ] Taksit ve havale/EFT seçenekleri ve maliyetleri belli
- [ ] Tüketiciye gösterilen fiyatlar KDV dâhil ve TL

---

## Bu işe özel sorular

1. Hangi fiyat araştırmalarını yaptın?
2. Mevcut ARPU ve dönüşüm oranın ne?
3. Ana değer ölçütün ne?
4. Fiyat açısından ana personaların kimler?
5. Self-servis mi, satış ekibiyle mi, karma mı satıyorsun?
6. Hangi fiyat değişikliklerini düşünüyorsun?
7. Fiyatları en son ne zaman güncelledin ve bir güncelleme takvimin var mı?
8. Hangi kanallarda satıyorsun ve her birinde komisyon sonrası net gelirin ne?

---

## İlgili skill'ler

- **`pazarlama:urun-pazarlama`**: Fiyat kararının dayandığı işletme bağlamı
- **`pazarlama:pazarlama-mevzuati`**: KDV dâhil gösterim, indirim ve üstü çizili fiyat, abonelik yenileme ve iptal, taksitli fiyat reklamı
- **`pazarlama:odeme-duvari`**: Uygulama içi yükseltme ekranları
- **`pazarlama:teklif-tasarimi`**: Hizmet, kurs ve yüksek tutarlı B2B teklifleri
- **`pazarlama:abone-kaybi`**: İptal akışları, elde tutma teklifleri, gelir kaybını azaltma
- **`pazarlama:donusum-optimizasyonu`**: Fiyat sayfası dönüşümünü iyileştirme
- **`pazarlama:yapay-zeka-seo`**: Fiyat sayfasını yapay zekâ için çıkarılabilir ve alıntılanabilir yapma
- **`pazarlama:yapisal-veri`**: Paketlerin ve fiyatların makinece okunması için Product/Offer yapısal verisi
- **`pazarlama:metin-yazarligi`**: Fiyat sayfası ve zam duyurusu metni
- **`pazarlama:pazarlama-psikolojisi`**: Fiyat psikolojisi ilkeleri
- **`pazarlama:ab-testi`**: Fiyat değişikliklerini test etme
- **`pazarlama:gelir-operasyonlari`**: Teklif onay süreçleri ve satış hattında fiyat
- **`pazarlama:satis-destegi`**: Teklif şablonları ve fiyat sunumları
- **`pazarlama:pazaryeri-listeleme`** (Türkiye'ye özel): Pazaryeri ürün kartı, komisyon ve kargo dâhil marj
- **`pazarlama:uygulama-magazasi`**: Uygulama mağazası sayfası ve mağaza tarafı

## Uyarlama notları

Evrensel bölümler (temeller, değer ölçütü, paketler, araştırma, fiyat artırma ve yayın yöntemi, fiyat sayfası ve incelemesi, kontrol listesi) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu; dolar basamakları (10/100/1.000 kuralı, "9 dolar tuzağı", "50 dolar iste" örneği, eski fiyat hesabı, küsurat örnekleri) oranlara ve TL'ye çevrildi; değer ölçütü örneklerine Türkiye karşılıkları eklendi; yıllık indirim enflasyon ve peşin tahsilat açısından yeniden yazıldı; "Türkiye'de fiyatın pratiği" bölümü (enflasyon güncellemesi ve duyurusu, KDV dâhil gösterim, taksit ve havale indirimi, komisyon sonrası net gelir, yurt dışı için bölgesel fiyat) ve yeni `references/turkiye-fiyat-pratikleri.md` eklendi; mevzuat noktaları `pazarlama:pazarlama-mevzuati` skill'ine bağlandı; referans dosyaları Türkçe adlarla uyarlandı; `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — pricing v2.1.7 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
