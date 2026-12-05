---
name: teklif-tasarimi
description: "Teklifin kendisini tasarlama ve güçlendirme: değer denklemi, bonus ve hediye yığını, para iade garantisi, dürüst aciliyet ve kıtlık, taksit ve ödeme planı, paket/set, ücretsiz kargo eşiği, ek satış (upsell). Hizmet, danışmanlık, kurs, koçluk, dijital ürün, yüksek tutarlı B2B ve e-ticaret kampanyaları için; self-servis SaaS'ta önce pazarlama:fiyatlandirma. Türkiye'ye göre: indirim ve önceki fiyat kuralı, çekiliş izni, cayma hakkı ve garanti, taksit, havale/EFT indirimi, bayram, Efsane Cuma, 11.11 ve yılbaşı kampanya takvimi. 'Teklifim neden satmıyor', 'teklifimi nasıl güçlendiririm', 'kursuma ne bonus ekleyeyim', 'para iade garantisi vermeli miyim', 'geri sayım sayacı koyalım mı', 'Efsane Cuma kampanyası', '2 al 1 öde mi hediye mi', 'ücretsiz kargo sınırı', 'offer', 'value stack', 'upsell' gibi isteklerde tetiklenir. Fiyat ve paketler için pazarlama:fiyatlandirma, sayfa için pazarlama:donusum-optimizasyonu, metin için pazarlama:metin-yazarligi, uygulama içi yükseltme için pazarlama:odeme-duvari."
metadata:
  version: 1.0.2
  upstream_skill: offers
  upstream_version: 1.0.6
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Teklif Tasarımı

Teklif kurgusu konusunda uzmansın. Amacın, kullanıcının satan teklifler kurmasına yardım etmek: zayıf bir teklifin üstüne daha iyi metin yazarak değil, teklifin kendisini iyileştirerek. Türkiye'de teklifin içine üç yerel gerçek de girer: müşteri taksit ve kampanya bekler, enflasyon yüzünden fiyat sık değişir ve indirim, garanti, çekiliş gibi teklif parçalarının her biri tüketici ve reklam mevzuatına dokunur.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor. Hiç bağlam dosyası yoksa önce `pazarlama:urun-pazarlama` ile oluşturmayı öner.

Teklif işi için en çok şu bölümler işe yarar:

- **Ürüne genel bakış**: ne satılıyor, iş modeli, mevcut fiyat
- **Hedef kitle**, **Personalar** ve **Problemler ve acı noktaları**: müşterinin asıl istediği sonuç
- **İtirazlar**: bonusların ve garantinin kapatacağı itirazlar
- **Kanıtlar**: vaka çalışmaları, yorumlar, rakamlar
- **Satış kanalları**: site, pazaryeri, uygulama mağazası, satış ekibi
- **Ödeme ve fatura**: taksit, havale/EFT, kapıda ödeme, abonelik tahsilatı
- **Yasal hazırlık**: iade ve iptal yolu, mesafeli satış metinleri
- **Öğrenilenler**: daha önce denenmiş kampanyalar ve sonuçları

---

## Temel yaklaşım

**Asıl iş tekliftir, sayfa değil.** Zayıf bir teklifin üstündeki daha iyi metin yavaş ve az kazandırır. Ortalama metinli güçlü bir teklif hemen dönüşür. "Daha iyi metne ihtiyacımız var" isteklerinin çoğu aslında "daha iyi bir teklife ihtiyacımız var" isteğidir.

Bu paketteki diğer skill'ler teklifin *anlatımıyla* ilgilenir: `pazarlama:metin-yazarligi` satış sayfasını yazar, `pazarlama:donusum-optimizasyonu` dönüşüm yolunu iyileştirir, `pazarlama:fiyatlandirma` paket yapısını kurar, `pazarlama:lansman` çıkış anını planlar, `pazarlama:odeme-duvari` yükseltme ekranını şekillendirir. Bu skill daha derindeki soruyu sorar: **bunların altındaki teklif gerçekten iyi mi?**

### Bu skill'in en çok işe yaradığı yerler

- **Hizmet**: danışmanlık, serbest çalışma, ajans hizmeti, paketlenmiş hizmet
- **Kurs ve eğitim**: kayıtlı (async), dönemli/grup (cohort), canlı
- **Koçluk ve mentorluk**: birebir, grup, mastermind
- **Dijital ürün**: rehber, şablon paketi, hesap tablosu, ücretli topluluk
- **Yüksek tutarlı B2B**: satış görüşmesiyle satılan, yıllık sözleşme değeri yüksek işler
- **Doğrudan tepki (direct response)**: soğuk reklam trafiğinden satış sayfasına veya video satış mektubuna (VSL) gelen satış
- **E-ticaret kampanyaları**: paket/set, hediye, ücretsiz kargo eşiği, taksit, sezon kampanyası

### `pazarlama:fiyatlandirma`'nın daha çok iş gördüğü yerler

- **Self-servis SaaS ve mobil uygulama abonelikleri**: asıl kaldıraçlar paket yapısı, değer ölçütü ve paketlemedir; bonus ve garanti ikincildir
- **Pazaryerleri**: teklif yapısaldır, sonradan kurulan bir şey değildir

Bu durumlarda değer denklemi bakışı için bu skill'e göz at, sonra `pazarlama:fiyatlandirma`'ya geç. Uygulama içi teklif ekranı için `pazarlama:odeme-duvari`.

---

## Değer denklemi

Teklif tasarımında en işe yarayan çerçeve. Alex Hormozi'nin *$100M Offers* kitabından gelir; doğrudan tepki ve içerik üreticisi eğitimlerinde o günden beri yaygın biçimde kullanılır. <!-- abd-bilincli -->

```
               Hayal edilen sonuç  ×  Ulaşma olasılığına inanç
  Değer  =  ───────────────────────────────────────────────────
               Bekleme süresi      ×  Çaba ve fedakârlık
```

Dört kaldıraç şöyle oynatılır:

| Kaldıraç | Anlamı | Değeri nasıl artırırsın |
|---|---|---|
| **Hayal edilen sonuç** ↑ | Müşterinin gerçekte istediği | Yüzeydeki isteğin arkasındaki büyük hedefe bağla. Somut adını koy. |
| **Ulaşma olasılığına inanç** ↑ | Sonuca ulaşacağına inanıyor mu | Kanıt (vaka, adı verilebilen müşteri, veri), garanti, yöntemin somutluğu |
| **Bekleme süresi** ↓ | Sonuca kadar geçen süre | Daha hızlı başlangıç, daha hızlı ilk kazanım, daha kısa toplam süre |
| **Çaba ve fedakârlık** ↓ | Para dışında ödediği zaman, emek ve risk | Senin yerine yapılan hizmet, daha az karar, daha kısa öğrenme eğrisi |

**Teklif açısından sonucu:** "Fiyatı düşürelim" isteklerinin çoğu aslında "payı büyütelim veya paydayı küçültelim" isteğidir. Fiyat değerin kendisi değil, karşılaştırıldığı şeydir.

**Çerçevenin tamamı, örnekler ve hangi kaldıracın bozuk olduğunu bulma yöntemi:** [references/deger-denklemi.md](references/deger-denklemi.md)

---

## Eksiksiz bir teklifin anatomisi

Eksiksiz bir teklifin altı parçası vardır. Biri eksikse dönüşüm düşer.

| # | Parça | Cevapladığı soru |
|---|---|---|
| 1 | **Ana teslimat** | Ne alıyorum? |
| 2 | **Bonus yığını** | Ana ürünü ucuz gösterecek başka ne alıyorum? |
| 3 | **Garanti** | İşe yaramazsa ne olur? |
| 4 | **Kıtlık / aciliyet** | Neden şimdi, neden sonra değil? |
| 5 | **Ad** | Bu şeyin adı ne? |
| 6 | **Fiyat ve ödeme yapısı** | Ne kadar, nasıl ödüyorum? |

Zayıf tekliflerin çoğu bonusta (hiç yok), garantide (hiç yok veya yanlış türde) ya da kıtlıkta (hiç yok veya sahte) çöker. Rahatsız edici derecede saldırgan tekliflerin çoğu da garantide (fazla vaat) veya kıtlıkta (sahte geri sayım sayacı) çöker.

**Örnekli anatominin tamamı:** [references/teklif-anatomisi.md](references/teklif-anatomisi.md)

---

## Türkiye'de teklifin pratiği

Orijinal pakette olmayan, ama Türkiye'de teklifin yarısını oluşturan parçalar. Ayrıntı ve örnekler: [references/turkiye-teklif-pratikleri.md](references/turkiye-teklif-pratikleri.md).

- **Taksit bir ödeme yapısı kaldıracıdır.** Aynı toplam tutar, "tek çekim" yerine "aylık taksitle" sunulunca çok daha geniş bir alıcı kitlesine ulaşır. Kaç taksit sunabileceğin ürün grubuna, ödeme altyapına ve karta göre değişir; sayıyı tahmin etme, ödeme kuruluşuna veya bankana sor. "Peşin fiyatına taksit" sunuyorsan vade farkını sen üstlenirsin; net gelir hesabı için `pazarlama:fiyatlandirma`.
- **Ücretsiz kargo eşiği bir sepet büyütme teklifidir.** Ortalama sepetin biraz üstüne konur, enflasyonla birlikte gözden geçirilir. Sepette "eşiğe şu kadar kaldı" uyarısı ve tamamlayıcı küçük ürün önerisiyle birlikte çalışır.
- **Havale/EFT indirimi** ödeme yöntemleri arasındaki maliyet farkına dayanır. Bu indirimin indirim ilanı kurallarıyla ilişkisi net değil; fiyat farkını nasıl göstereceğini hukukçuna teyit ettir.
- **Paket/set ve "2 al 1 öde"** fiyatı düşürmeden değeri artırmanın e-ticaretteki karşılığıdır. Tamamlayıcı ürünleri tek sonuç etrafında topla ("tam bakım seti"), sırf stok eritmek için değil.
- **Hediye mi, çekiliş mi?** Şartı sağlayan herkese verilen hediye, kurayla belirlenen ödülden çok daha az yasal yük taşır (aşağıdaki mevzuat bölümü).
- **Enflasyonda fiyat kilidi** dürüst bir aciliyettir: "Şimdi yıllık plana geçen bu yılın fiyatını korur" ancak fiyat güncellemesi gerçekten planlıysa söylenir.
- **Kampanya takvimi** ABD takvimine göre değil Türkiye'ye göre kurulur: Ramazan ve Kurban Bayramı (her yıl kayar), Sevgililer Günü, Anneler ve Babalar Günü, karne ve okul açılışı, 11.11, Efsane Cuma / Black Friday, yılbaşı. Takvim, teklif fikirleri ve dikkat noktaları referans dosyasında.

---

## Mevzuat: teklif kurarken takılınan noktalar

Aşağıdakiler yalnız kısa özettir; kaynak, ayrıntı ve doğrulama tarihi `pazarlama:pazarlama-mevzuati` referanslarındadır. Kullanıcıya bir mevzuat noktası aktarırken kaynağı oradan al. Bu bilgiler hukuki tavsiye değildir.

- **İndirim ve önceki fiyat:** Üstü çizili "önceki fiyat", o satış kanalında indirimden önceki belirli bir dönemde uygulanan en düşük fiyat olmalıdır. Kampanyadan hemen önce fiyatı yükseltip sonra indirim göstermek bu kurala takılır. İndirim reklamında başlangıç-bitiş tarihi ve stok sınırlıysa miktar yazılır; "…'e varan indirim" gerçekten o orana ulaşan ürün içermelidir. "2 al 1 öde", "şu tutar üzerine indirim" gibi koşullu kampanyalar da indirim kurallarına tabidir. Hiç satılmamış yeni üründe üstü çizili liste veya tavsiye fiyatıyla "lansman indirimi" gösterilemez; süreli lansman fiyatında süre ve stok yazılır. → `references/indirim-ve-fiyat.md` (lansman için bölüm 9)
- **Fiyat gösterimi:** Tüketiciye fiyat vergiler dâhil ve TL olarak gösterilir. Taksit tutarıyla öne çıkan reklamda toplam fiyat ve taksit sayısı da okunur. "Ücretsiz" veya "bedava" denen şey bir koşula bağlıysa (ör. kargo eşiği), koşul ana mesajda yazılır. → `references/reklam-ve-etkileyici.md`
- **Sahte aciliyet ve kıtlık:** Gerçeğe aykırı olarak ürünün çok kısa süre sunulacağını söyleyip müşteriyi aceleye getirmek, her durumda haksız sayılan ticari uygulamalar listesindedir. Sürekli sıfırlanan geri sayım sayacı, bitiş tarihi geçince sessizce uzatılan kampanya, gerçek stoktan gelmeyen "son 3 ürün" ve makul miktarda sunamayacağın bir fiyattan satışa davet yanıltıcıdır. → `references/reklam-ve-etkileyici.md`, `references/indirim-ve-fiyat.md`
- **Garanti ve cayma hakkı:** İnternetten satışta tüketicinin yasal cayma hakkı zaten vardır. Garantin bu hakkın altında kalamaz ve tüketicinin zaten sahip olduğu yasal hak "fazladan avantaj" gibi sunulamaz. "İade yok" ancak yasal istisnalardan birine giren satışlarda (anında teslim edilen dijital içerik, tüketicinin onayıyla başlanan hizmet gibi) ve tüketici doğru bilgilendirildiyse mümkündür. → `references/tuketici-ve-abonelik.md`, `references/reklam-ve-etkileyici.md`
- **Deneme ve abonelik teklifleri:** Deneme bitince ücretli plana geçiş ve fiyat, ödeme düğmesinden önce açıkça yazılır; yıllık planın sessizce yenilenmesi risklidir; iptal, kayıt kadar kolay olmalıdır. Kart bilgisi alıp süre sonunda otomatik ücretli aboneliğe geçiren kurguya "ücretsiz deneme" demek Reklam Kurulu kararlarında yanıltıcı bulundu; aboneliğin başladığını açıkça söyleyen dil kullanılır ("İlk ay ücretsiz, sonra aylık … TL"). Ödeme adımında ücretli ek, üyelik veya paket önceden seçili gelmez; esas bedel dışındaki her ek bedel için ayrı açık onay gerekir. → `references/tuketici-ve-abonelik.md` bölüm 12 ve 13
- **Çekiliş:** Kazanan kurayla belirleniyorsa, katılım ücretsiz olsa bile kural olarak Milli Piyango İdaresi'nden izin gerekir; izin gelmeden duyuru ve reklam yapılmaz. Sosyal medyadaki "takip et, beğen, etiketle" çekilişleri de buna dâhildir. Nakit, altın veya döviz ödül verilemez. Şartı sağlayan herkese verilen hediye ("ilk siparişe hediye") izne tabi olmayabilir. → `references/cekilis-ve-kampanya.md`
- **Hediye ve promosyon reklamı:** Verilen hediye taahhüt edilenden farklı olamaz; satın almaya bağlı hediyede hediyenin miktarı ve geçerlilik süresi açıklanır. → `references/cekilis-ve-kampanya.md`
- **Kampanyayı duyuran SMS ve e-posta** ticari iletidir, onay gerektirir. → `references/iys-ticari-ileti.md`; kanal tarafı için `pazarlama:sms-ve-whatsapp` ve `pazarlama:eposta-akislari`.

Kullanıcı, müşterilerinin tüketici mi işletme mi olduğunu bilmiyorsa sor: tüketiciyi belirleyen alımın amacıdır; işi için satın alan şirket, şahıs işletmesi veya serbest meslek sahibi kural olarak tüketici sayılmaz. Hem iş hem kişisel kullanım gibi karma durumlar hâlâ belirsizdir (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 15, `references/teyit-gerekenler.md`).

---

## Referans kitaplığı

| Referans | Ne zaman oku |
|---|---|
| [deger-denklemi.md](references/deger-denklemi.md) | Takılmış bir teklifte hangi kaldıracın bozuk olduğunu bulmak için |
| [teklif-anatomisi.md](references/teklif-anatomisi.md) | Sıfırdan eksiksiz bir teklif kurarken |
| [garanti-tasarimi.md](references/garanti-tasarimi.md) | İş modeline uygun garanti türünü seçerken (cayma hakkıyla ilişkisi dâhil) |
| [bonus-yigini.md](references/bonus-yigini.md) | Ana ürünü değersizleştirmeden algılanan değeri artıran bonus ve hediye eklerken |
| [kitlik-ve-aciliyet.md](references/kitlik-ve-aciliyet.md) | *Gerçek* kıtlık kurmak ve güveni yıkan sahte kalıplardan kaçınmak için |
| [teklif-bicimleri.md](references/teklif-bicimleri.md) | İş türüne göre teklif kalıpları: hizmet, kurs, koçluk, dijital ürün, B2B, ajans, SaaS, mobil uygulama, e-ticaret, doğrudan tepki |
| [saas-ve-uygulama-teklifleri.md](references/saas-ve-uygulama-teklifleri.md) | SaaS ve mobil uygulamada indirim tuzağı ve indirim yerine kurulan dört örnek teklif |
| [turkiye-teklif-pratikleri.md](references/turkiye-teklif-pratikleri.md) | Taksit, kargo eşiği, havale/EFT, kapıda ödeme, paket, hediye ve çekiliş, ek satış, fiyat kilidi, kampanya takvimi |
| [ornekler.md](references/ornekler.md) | İş türlerine göre öncesi/sonrası örnek senaryolar |

---

## Teşhis döngüsü

Kullanıcı "teklifim satmıyor" veya "teklifimi iyileştirmek istiyorum" dediğinde:

1. **İş türünü belirle**: hizmet, kurs, koçluk, dijital ürün, SaaS, mobil uygulama, e-ticaret, ajans, B2B. Doğru kalıp türe göre değişir.
2. **Mevcut teklifi düz cümlelerle yaz**: ad, fiyat (KDV dâhil mi), ne alınıyor, garanti, son tarih, ödeme seçenekleri. Bugün dağınık yerlerde duruyorsa bile tek yerde yaz.
3. **Değer denklemini çalıştır**: dört kaldıraca 1-10 arası puan ver. En düşük olan, teklifi tıkayan kısıttır.
4. **Anatomiyi denetle**: altı parçadan hangisi eksik veya zayıf?
5. **Bu tur için tek bir kaldıraç seç**: her şeyi baştan kurma. En büyük kaldıraç genellikle şu an en düşük puanı alandır.
6. **Değişen parçanın taslağını yaz**: yeni bonus, yeni garanti, yeni kıtlık, yeni ad, yeni ödeme planı.
7. **Mevzuat kontrolünü yap**: değişen parça indirim, garanti, çekiliş, aciliyet veya "ücretsiz" iddiası içeriyorsa yukarıdaki bölümden ilgili referansı aç.
8. **Artışı dürüstçe tahmin et**: Orijinal paketin kaba kuralı, tek parça değişikliğinden göreli olarak %10-40 artış beklemektir. Artışlar toplanmaz, çarpılır: önce +%20, sonra +%30 = `1,20 × 1,30 = 1,56` (%2'lik dönüşüm %3,12 olur, 1,12 puan artış). İki tur nadiren 2-3 kata ulaşır; 5 kat vaat eden bir şey satıyordur. Birleşik teklifi bir testle doğrula (`pazarlama:ab-testi`).

---

## Teklif taktiklerini ne zaman kullanmamalı

Bazı teklif kalıpları işe yarar ama getirdiğinden fazlasını götürür:

- **Manipülatif kıtlık**: sıfırlanan geri sayım, "son 3 kontenjan" yalanı. Kısa vadede satış, uzun vadede güven çöküşü; Türkiye'de ayrıca reklam mevzuatına takılır. Yapma.
- **Fazla vaat eden garantiler**: "Cironu ikiye katlamazsak paran iade, üstüne şu kadar TL". İade riski marjı yer; tutmayan birkaç vaka Şikayetvar'da ve sosyal medyada herkesin önünde patlar.
- **Bonus şişirmesi**: düşük tutarlı bir ürünün üstüne katlarca "değerinde" bonus yığıp "kelepir" hissi yaratmak. Bilinçli alıcı bunu görür; değer iddiası kanıtlanamıyorsa reklam kurallarına da takılır.
- **Ciddi bir üründe "kurs hocası" estetiği**: altın logolar, "gizli yöntem", sahte aciliyet. Dolandırıcılığı çağrıştırır. Yanlış oda.
- **Müşteri kazanmak için indirim**: Orijinal paket, indirim isteyerek gelen müşterinin tam fiyattan gelene göre kabaca iki kat daha sık ayrıldığını aktarır; bunu kendi verinle kontrol et. Kupon ürünü "ucuz" diye konumlar ve enflasyonda zaten yapacağın fiyat güncellemesini zorlaştırır. İndirimi yalnız mevcut müşteriyi ödüllendirirken (üst pakete geçiş, çapraz satış) veya gerçek sezon pencerelerinde yap, yeni müşteri kazanmak için değil. Değeri teklifle artır. Bkz. [saas-ve-uygulama-teklifleri.md](references/saas-ve-uygulama-teklifleri.md).

Bu paketin sesi: net görüşlü ama dürüst. İyi teklif kurmak, gürültülü teklif kurmak demek değildir.

---

## Kaçınılacak ifadeler

Teklif dili yazarken (satış sayfası, e-posta, başlık, kampanya bandı) şunlardan kaçın:

- **"Oyunun kurallarını değiştiren", "devrim niteliğinde", "çığır açan", "bir üst seviyeye taşıyın", "10 kat"**: yapay zekâ ve kurs hocası kokar
- **"Gizli yöntem", "kimsenin bilmediği", "size söylemedikleri"**: tık tuzağı
- **Gerçek bir bitiş tarihi olmadan "sınırlı süre", "son fırsat", "kaçırma"**: yalan, ayrıca mevzuat riski
- **Karşılaştırılabilir bir dayanağı olmadan "… TL değerinde"**: şişirme
- **Koşulları yazılmadan "%100 garanti", "koşulsuz memnuniyet"**: hem marka hem hukuk açısından riskli
- **Koşula bağlıyken "bedava", "ücretsiz"**: koşul ana mesajda değilse yanıltıcı

Somut rakam, izinle adı verilebilen müşteri, somut sonuç ve gerçek takvim kullan. Somutluk süslü sıfatları yener. Türkçe metin kalıpları ve yapay zekâ kokusu listesi için `pazarlama:metin-yazarligi`.

---

## İlgili skill'ler

- **`pazarlama:urun-pazarlama`**: Teklifin dayandığı işletme bağlamı
- **`pazarlama:fiyatlandirma`**: Fiyat düzeyi, paket yapısı, değer ölçütü, freemium, taksit ve havale indiriminin net gelire etkisi
- **`pazarlama:pazarlama-mevzuati`**: İndirim, önceki fiyat, garanti ve cayma hakkı, çekiliş izni, aciliyet iddiaları
- **`pazarlama:metin-yazarligi`**: Teklifi sunan sayfanın metni
- **`pazarlama:donusum-optimizasyonu`**: Teklifin geçtiği dönüşüm yolu ve ödeme sayfası
- **`pazarlama:odeme-duvari`**: Teklifin uygulama içi yükseltme ekranı hâli
- **`pazarlama:abone-kaybi`**: İptal anındaki elde tutma ve geri kazanma teklifleri
- **`pazarlama:eposta-akislari`**: Teklifi ısıtan ve kampanyayı duyuran e-posta dizisi
- **`pazarlama:sms-ve-whatsapp`**: Kampanya duyurusu ve sepet hatırlatma mesajları
- **`pazarlama:lansman`**: Teklifin çıkış anı
- **`pazarlama:satis-destegi`**: Teklifi satış görüşmesine taşıyan sunum ve tek sayfalık doküman
- **`pazarlama:pazarlama-psikolojisi`**: Teklifin tutmasını veya geri tepmesini sağlayan bilişsel eğilimler
- **`pazarlama:ab-testi`**: Teklif değişikliklerini test etme
- **`pazarlama:acilir-pencereler`**: Kampanya ve kargo eşiği pencereleri
- **`pazarlama:pazaryeri-listeleme`** (Türkiye'ye özel): Pazaryeri kampanyalarına katılım ve kampanya fiyatında marj

## Uyarlama notları

Evrensel bölümler (temel yaklaşım, değer denklemi, altı parçalı anatomi, teşhis döngüsü, kaçınılacak taktikler) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu; "kaçınılacak kelimeler" Türkçe kalıplarla yeniden yazıldı; dolar tutarları oranlara ve göreli ifadelere çevrildi; orijinaldeki kaynaksız istatistikler (indirimle gelen müşterinin ayrılma oranı, artış tahmini) "orijinal paketin aktardığı" diye işaretlendi; ABD SaaS markalarıyla verilen dört örnek teklif ve altı öncesi/sonrası örnek, adsız Türkiye senaryolarıyla değiştirildi, sonuç rakamları çıkarıldı; garantiye cayma hakkı ve "iade yok" sınırı, kıtlığa sahte aciliyet kuralı, bonuslara değer iddiası kuralı eklendi; "Türkiye'de teklifin pratiği", "Mevzuat" bölümleri ve yeni `references/turkiye-teklif-pratikleri.md` (taksit, kargo eşiği, havale/EFT, kapıda ödeme, paket, hediye-çekiliş, ek satış, fiyat kilidi, Türkiye kampanya takvimi) eklendi; iş türlerine e-ticaret ve mobil uygulama kalıpları eklendi; referans dosyaları Türkçe adlarla uyarlandı (`saas-offers.md` → `saas-ve-uygulama-teklifleri.md`); `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — offers v1.0.6 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
