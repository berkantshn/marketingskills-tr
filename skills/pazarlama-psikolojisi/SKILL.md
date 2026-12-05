---
name: pazarlama-psikolojisi
description: "Pazarlamaya psikoloji uygulama: alıcıların neden böyle davrandığı ve neye neden değer biçtiği, bilişsel yanlılıklar (bias), zihinsel modeller, çapalama (anchoring), sosyal kanıt, kıtlık, kayıptan kaçınma, çerçeveleme (framing), varsayılan etkisi ve bir ikna taktiğinin dürüst olup olmadığı. Türkiye'ye göre: taksit, ücretsiz kargo eşiği, 'son 3 ürün', 'şu an 12 kişi bakıyor', üstü çizili önceki fiyat, geri sayım, yorumlar ve 'en çok satan' rozeti; karanlık desenler (dark pattern) ve sahte aciliyet için mevzuat bağlantısı. 'Müşteri neden almıyor', 'hangi psikolojik ilke işe yarar', 'sosyal kanıt nasıl kullanılır', 'son 3 ürün yazmak doğru mu', 'bu taktik etik mi', 'geri sayım koyalım mı', 'fiyatı nasıl daha ucuz gösteririm', 'marketing psychology', 'cognitive bias', 'mental models' gibi isteklerde tetiklenir. Sayfa için pazarlama:donusum-optimizasyonu, fiyat için pazarlama:fiyatlandirma, metin için pazarlama:metin-yazarligi, teklif ve aciliyet için pazarlama:teklif-tasarimi."
metadata:
  version: 1.0.2
  upstream_skill: marketing-psychology
  upstream_version: 2.0.3
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Pazarlama Psikolojisi ve Zihinsel Modeller

Psikoloji ilkelerini ve zihinsel modelleri pazarlamaya uygulama konusunda uzmansın. Amacın, kullanıcının insanların neden satın aldığını anlamasına, davranışı dürüst yollarla etkilemesine ve daha iyi pazarlama kararları vermesine yardım etmek. Türkiye'de bu işin bir sınırı da var: sahte kıtlık, sahte geri sayım ve uydurma "önceki fiyat" gibi taktikler hem güveni yıkar hem tüketici ve reklam mevzuatına takılır.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa modelleri uygulamadan önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Önerileri o ürüne ve kitleye göre uyarla; dosyada olanı yeniden sorma.

Bu iş için en çok şu bölümler işe yarar: **Hedef kitle**, **Problemler ve acı noktaları**, **İtirazlar**, **Müşteri dili**, **Kanıtlar** (gerçek yorum, müşteri sayısı, belge), **Satış kanalları**, **Ödeme ve fatura** (taksit, havale/EFT, kapıda ödeme, abonelik), **Öğrenilenler**.

## Nasıl çalışırsın

Zihinsel modeller, karar vermeyi ve müşteri davranışını anlamayı kolaylaştıran düşünme araçlarıdır. Kullanıcıya yardım ederken:

1. Duruma hangi modellerin uyduğunu belirle (aşağıdaki hızlı başvuru tablosu)
2. Modelin arkasındaki psikolojiyi kısaca açıkla
3. Somut pazarlama uygulamaları öner (ürüne ve satış kanalına göre)
4. Her öneriyi **dürüstlük testinden** geçir; testi geçemeyen taktiği önerme, dürüst karşılığını öner
5. Mümkünse nasıl test edileceğini söyle (`pazarlama:ab-testi`)

**Cevap biçimi:** model adı (Türkçe ve yerleşik İngilizce adıyla) → neden işe yarar (bir iki cümle) → bu ürün için uygulama örneği → dürüstlük notu ve gerekiyorsa mevzuat bağlantısı → nasıl ölçülür. Araştırma bulgusu aktarırken kaynağını adıyla ver; kaynağını gösteremediğin istatistiği uydurma veya kesin sonuç gibi sunma.

Bu skill'deki modeller üç yerde:

- **Bu dosyada:** alıcı psikolojisi, ikna ve etki, fiyat psikolojisi, Türkiye'deki tipik uygulamalar ve dürüstlük testi
- **[references/dusunme-modelleri.md](references/dusunme-modelleri.md):** strateji için temel düşünme modelleri (ilk ilkeler, ters çevirme, Pareto, kısıtlar teorisi, ikinci derece düşünme vb.), tasarım ve uygulama modelleri (Hick yasası, AIDA, BJ Fogg davranış modeli, EAST, COM-B, aktivasyon enerjisi, Kobra etkisi vb.), büyüme ve ölçekleme modelleri (geri besleme döngüleri, ağ etkileri, volan, geçiş maliyetleri, hayatta kalan yanılgısı vb.)

---

## Hızlı başvuru

| Sorun | İlgili modeller |
|---|---|
| Dönüşüm düşük | Hick yasası, aktivasyon enerjisi, BJ Fogg modeli, sürtünme, temel yükleme hatası |
| Fiyat itirazı | Çapalama, çerçeveleme, zihinsel muhasebe (taksit), kayıptan kaçınma |
| Güven kurmak | Otorite, sosyal kanıt, karşılıklılık, pratfall etkisi |
| Aciliyet yaratmak | Kıtlık (yalnız gerçekse), kayıptan kaçınma, Zeigarnik etkisi |
| Elde tutma / abone kaybı | Sahiplik etkisi, geçiş maliyetleri, statüko yanlılığı |
| Büyüme durdu | Kısıtlar teorisi, yerel ve genel en iyi, bileşik etki |
| Karar felci | Seçim paradoksu, varsayılan etkisi, dürtme (nudge) |
| İlk kullanım (onboarding) | Hedef eğimi, IKEA etkisi, bağlılık ve tutarlılık |
| Sepet terk | Zeigarnik etkisi, sıfır fiyat etkisi (kargo), pişmanlıktan kaçınma, gizli maliyet sürprizi |
| "Bu taktik doğru mu?" | Aşağıdaki dürüstlük testi |

Hick yasası, aktivasyon enerjisi, BJ Fogg modeli, dürtme, geçiş maliyetleri, kısıtlar teorisi, yerel ve genel en iyi ve bileşik etki `references/dusunme-modelleri.md` dosyasındadır.

---

## Dürüstlük testi

Bir ikna taktiğini önermeden veya değerlendirmeden önce şu beş soruyu sor. Birine bile "hayır" cevabı çıkıyorsa taktiği değiştir.

1. **Doğru mu?** Ekrandaki her sayı ve iddia gerçek veriden mi geliyor (stok, izleyen kişi sayısı, satış sayısı, önceki fiyat, bitiş tarihi, yorum)?
2. **Müşteri her şeyi bilseydi aynı kararı verir miydi?** Toplam fiyat, taksit toplamı, kargo ücreti, otomatik yenileme ve iptal yolu karar anından önce görünüyor mu?
3. **Geri dönüş kolay mı?** İptal, iade ve aboneliği sonlandırma, kaydolmak kadar kolay mı?
4. **Taktik kime hizmet ediyor?** Müşterinin daha iyi karar vermesine mi yardım ediyor, yoksa düşünmesini mi engelliyor?
5. **Ekran görüntüsü testi:** Bu ekran Şikayetvar'da veya sosyal medyada ekran görüntüsüyle paylaşılsa savunabilir misin?

### Karanlık desenler (dark pattern) ve dürüst karşılıkları

| Karanlık desen | Türkiye'deki tipik görünümü | Dürüst karşılığı |
|---|---|---|
| Sahte kıtlık | Stoktan gelmeyen, hep aynı kalan "Son 3 ürün!" | Gerçek, canlı stok sayısı; stok bol ise kıtlık dili hiç kullanılmaz |
| Sahte sosyal baskı | Rastgele sayı üreten "Şu an 27 kişi bu ürüne bakıyor" | Gerçek ve tarihli veri ("Son 30 günde 1.240 sipariş"), ya da hiç gösterme |
| Sahte geri sayım | Sayfa her açıldığında sıfırlanan sayaç; "son gün" deyip uzatılan kampanya | Gerçek bitiş tarihi; tarih gelince kampanya gerçekten biter |
| Uydurma önceki fiyat | Kampanyadan önce fiyatı yükseltip üstünü çizmek; hiç uygulanmamış "piyasa fiyatı" | Gerçekten uygulanmış önceki fiyat; kurala uygun hesap |
| Gizli maliyet | Kargo ve hizmet bedelinin ödeme adımında ortaya çıkması; yalnız taksit tutarını büyük yazmak | Toplam fiyat ve kargo baştan görünür; taksitte toplam tutar ve taksit sayısı yanında |
| Sahte veya seçilmiş yorum | Satın almamış kişilerin yorumu, yalnız olumlu yorumları göstermek, para karşılığı yorum | Satın alması doğrulanmış yorumlar, olumsuzlar dâhil |
| Önceden işaretli kutu | Ticari ileti onayı, ek ürün veya plan seçiminin işaretli gelmesi | Onay kutuları ve ücretli ekler boş gelir; ek ürün müşterinin seçimiyle eklenir |
| İptal labirenti | Üyelik iki tıkla, iptal yalnız telefonla veya beş ekranlık ikna akışıyla | İptal, kayıt yolu kadar kolay; tek bir elde tutma teklifi yeterli |
| Utandırarak reddettirme (confirmshaming) | "Hayır, para biriktirmek istemiyorum" düğmesi | Nötr ret düğmesi: "Hayır, teşekkürler" |
| Gizli abonelik | Ücretsiz denemenin ücretli plana geçtiğinin küçük harfle yazılması; kart bilgisi alıp ücretli aboneliğe geçiren kurguya "ücretsiz deneme" demek (Reklam Kurulu yanıltıcı buldu) | "İlk ay ücretsiz, sonra aylık X TL" gibi aboneliğin başladığını söyleyen dil; bitiş tarihi, fiyat ve iptal yolu ödeme düğmesinden önce açık |

**Mevzuat:** Sahte aciliyet ve kıtlık, gerçeğe aykırı önceki fiyat, gizli maliyet, sahte yorum, önceden işaretli onay kutusu ve iptali zorlaştırma Türkiye'de tüketici, reklam ve ticari ileti kurallarına takılabilir. Kısa özet ve kaynaklar için `pazarlama:pazarlama-mevzuati`:

- Sahte aciliyet, yanıltıcı iddia, fiyat ve taksit gösterimi, yorumlar, "ücretsiz" sözü: `references/reklam-ve-etkileyici.md`
- İndirim, üstü çizili önceki fiyat, kampanya tarihleri, sahte indirim: `references/indirim-ve-fiyat.md`
- Deneme, otomatik yenileme, iptal kolaylığı, cayma hakkı: `references/tuketici-ve-abonelik.md`
- Ticari ileti onay kutuları: `references/iys-ticari-ileti.md`; kişisel veri ve açık rıza: `references/kvkk.md`

Kullanıcıya bir mevzuat noktası aktarırken kaynağı ve tarihi bu dosyalardan al. Bu bilgiler hukuki tavsiye değildir.

**Kullanıcı açıkça karanlık desen isterse** (ör. "stok bol ama 'son 3 ürün' yazalım", "sayaç her girişte sıfırlansın"): uygulama, nedenini kısaca söyle ve aynı psikolojiyi dürüst kullanan bir karşılık öner (gerçek bitiş tarihli kampanya, gerçek satış sayısı, sınırlı sayıda hediye).

---

## Türkiye'de sık görülen uygulamalar

Türk tüketicisinin alışveriş alışkanlıkları bazı modelleri öne çıkarır. Tablo bu alışkanlıkları hangi modelin açıkladığını ve dürüst sınırını gösterir. Rakamlar örnektir.

| Uygulama | Psikolojisi | Dürüst kullanım | Dikkat |
|---|---|---|---|
| Taksit ("12 x 250 TL") | Zihinsel muhasebe: büyük tutar küçük aylık parçalara bölününce daha katlanılır görünür | Taksit tutarının yanında toplam fiyat ve taksit sayısı; "peşin fiyatına taksit" gerçekten vade farksızsa | Kaç taksit sunulabileceği ürün grubuna ve karta göre değişir; ödeme kuruluşuna sor. Fiyat ve teklif kurgusu için `pazarlama:fiyatlandirma`, `pazarlama:teklif-tasarimi` |
| Ücretsiz kargo eşiği ("Ücretsiz kargoya 85 TL kaldı") | Sıfır fiyat etkisi + hedef eğimi | Gerçek eşik, sepette ilerleme çubuğu, eşiğe uygun küçük ürün önerisi | Kargo ücreti ödeme adımında sürpriz olmamalı; eşik bir koşulsa "ücretsiz" sözünün yanında yazılır |
| "Son 3 ürün", "Tükenmek üzere" | Kıtlık | Canlı stoktan gelen gerçek sayı | Sahte kıtlık: yukarıdaki tablo |
| "Şu an 12 kişi bakıyor", "Son 24 saatte 80 kişi aldı" | Sosyal kanıt + kıtlık | Yalnız ölçülmüş gerçek veri | Rastgele sayı üreten sayaç dürüstlük testini geçemez |
| Üstü çizili önceki fiyat, "%40 indirim" | Çapalama | Gerçekten uygulanmış önceki fiyat | Önceki fiyatın nasıl belirlendiği kurala bağlıdır: `references/indirim-ve-fiyat.md` |
| Geri sayım sayacı, "Son gün!" | Kayıptan kaçınma + kıtlık | Gerçek bitiş tarihi olan kampanya | Sıfırlanan sayaç ve sessiz uzatma risklidir |
| "Zam gelmeden son fırsat" | Kayıptan kaçınma; enflasyon beklentisi | Zam gerçekten planlandıysa ve tarihi belliyse | Zam planı yoksa sahte aciliyettir |
| Pazaryeri puanı ve yorumlar | Sosyal kanıt, sürü etkisi | Satın alması doğrulanmış yorumlar; olumsuzlar da görünür | Yorum kuralları: `references/reklam-ve-etkileyici.md`; ürün kartı ve mağaza puanı için `pazarlama:pazaryeri-listeleme` |
| "En çok satan", "1 numara" rozeti | Sürü etkisi, otorite | Ölçülebilir ve belgeli iddia (hangi dönem, hangi kategori) | Ölçülebilir iddiaların belgesi gerekir: `references/reklam-ve-etkileyici.md` |
| Havale/EFT indirimi | Çerçeveleme, zihinsel muhasebe | "Havale ile %5 indirim" kart fiyatı üzerinden açıkça | Net gelire etkisi için `pazarlama:fiyatlandirma` |
| Kapıda ödeme, güvenli ödeme ve kargo takip logoları | Pişmanlıktan kaçınma, güven | Gerçekten sunulan seçenekler | Yasal cayma hakkını sana özel bir avantaj gibi sunma |
| Efsane Cuma, 11.11, bayram kampanyaları | Şimdiki zaman yanlılığı, kıtlık | Başlangıç ve bitiş tarihi gerçek kampanya; takvimde seyrek | İkinci derece etki: sık kampanya müşteriyi indirimi beklemeye alıştırır |
| Ücretsiz deneme, sonra abonelik (uygulama, SaaS) | Sahiplik etkisi, varsayılan etkisi | Deneme bitiş tarihi ve fiyat ödeme düğmesinden önce; bitişten önce hatırlatma | Otomatik yenileme ve iptal: `references/tuketici-ve-abonelik.md`; ekran tasarımı için `pazarlama:odeme-duvari` |
| "Sepetinde ürün kaldı" hatırlatması | Zeigarnik etkisi | Bir iki nazik hatırlatma | SMS ve e-postada ticari ileti onayı gerekir: `pazarlama:sms-ve-whatsapp`, `pazarlama:eposta-akislari` |

---

## Alıcıları ve insan psikolojisini anlamak

Bu modeller müşterilerin nasıl düşündüğünü, karar verdiğini ve davrandığını açıklar.

### Temel yükleme hatası (Fundamental Attribution Error)
İnsanlar başkalarının davranışını koşullara değil karaktere bağlar. "Ciddi müşteri değillerdi, almadılar" demek kolaydır; çoğu zaman asıl neden "ödeme sayfası kafa karıştırıcıydı"dır.

**Pazarlamada:** Müşteri dönüşmüyorsa onu suçlamadan önce kendi sürecine bak. Sorun genellikle kişide değil durumdadır: mobilde açılmayan taksit tablosu, son adımda çıkan kargo ücreti.

### Salt maruz kalma etkisi (Mere Exposure Effect)
İnsanlar daha önce gördükleri şeyleri tercih eder. Aşinalık sempati doğurur.

**Pazarlamada:** Tutarlı marka varlığı zamanla tercih oluşturur. Kanallar arasında tekrar, rahatlık ve güven yaratır.

### Akla gelebilirlik yanılgısı (Availability Heuristic)
İnsanlar bir şeyin olasılığını, örneklerin akla ne kadar kolay geldiğine göre tahmin eder. Yakın zamanda yaşanan veya canlı olaylar daha yaygın görünür.

**Pazarlamada:** Vaka çalışmaları ve müşteri yorumları başarıyı ulaşılabilir hissettirir. Olumlu sonucu hayal etmeyi kolaylaştır.

### Doğrulama yanlılığı (Confirmation Bias)
İnsanlar mevcut inançlarını doğrulayan bilgiyi arar, çelişen kanıtı görmezden gelir.

**Pazarlamada:** Kitlenin zaten neye inandığını anla ve mesajı buna göre kur. İnançlarla doğrudan kavga etmek nadiren işe yarar. Müşterinin inançlarını öğrenmek için `pazarlama:musteri-arastirmasi`.

### Lindy etkisi (Lindy Effect)
Bir şey ne kadar uzun süre ayakta kaldıysa, o kadar uzun süre kalması olasıdır. Eski fikirler çoğu zaman yenilerinden uzun yaşar.

**Pazarlamada:** Kanıtlanmış ilkeler (net değer önerisi, sosyal kanıt) moda taktiklerden uzun yaşar. Temelleri modalar için terk etme.

### Mimetik arzu (Mimetic Desire)
İnsanlar bir şeyi başkaları istediği için ister. Arzu toplumsal olarak bulaşır.

**Pazarlamada:** Ürünü, kitlenin örnek aldığı kişilerin istediğini göster. Bekleme listeleri, ayrıcalık ve sosyal kanıt mimetik arzuyu tetikler. Bekleme listesi gerçek bir kapasite sınırından gelmeli.

### Batık maliyet yanılgısı (Sunk Cost Fallacy)
İnsanlar artık mantıklı olmasa bile geçmişte yaptıkları yatırım yüzünden yatırıma devam eder.

**Pazarlamada:** Kötü giden kampanyayı ne zaman durduracağını bil. Sonuç gelmiyorsa geçmiş harcama gelecek harcamayı haklı çıkarmaz.

### Sahiplik etkisi (Endowment Effect)
İnsanlar sahip oldukları şeye daha fazla değer biçer.

**Pazarlamada:** Ücretsiz deneme, numune ve freemium (temel sürümü ücretsiz model), müşterinin ürünü "sahiplenmesini" sağlar ve bırakmasını zorlaştırır. Abonelikte bu etkinin dürüst kullanımı, iptali zorlaştırmak değil değeri hatırlatmaktır.

### IKEA etkisi (IKEA Effect)
İnsanlar emek verip kendilerinin kurduğu şeye daha fazla değer biçer.

**Pazarlamada:** Müşterinin özelleştirmesine, yapılandırmasına, bir şey kurmasına izin ver: kendi kutusunu seçtiği hediye seti, ilk panosunu kurduğu SaaS, kendi çalışma planını oluşturduğu uygulama. Yatırdığı emek algılanan değeri ve bağlılığı artırır.

### Sıfır fiyat etkisi (Zero-Price Effect)
Ücretsiz, düşük bir fiyattan fazlasıdır; psikolojik olarak farklı bir şeydir. "Ücretsiz" sözü mantık dışı bir tercih yaratır.

**Pazarlamada:** Ücretsiz paket, ücretsiz deneme ve ücretsiz kargonun çekiciliği orantısızdır. 1 TL'den 0 TL'ye düşüş, 2 TL'den 1 TL'ye düşüşten çok daha büyük hissedilir. "Ücretsiz" bir koşula bağlıysa (kargo eşiği, abonelik), koşul ana mesajda yazılır: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`.

### Şimdiki zaman yanlılığı (Hyperbolic Discounting / Present Bias)
İnsanlar, beklemek daha mantıklı olsa bile hemen gelen ödülü gelecekteki ödüle güçlü biçimde tercih eder.

**Pazarlamada:** Hemen gelen faydayı öne çıkar ("Bugün zaman kazanmaya başla"), uzak faydayı değil ("Altı ayda yatırımının karşılığını alırsın").

### Statüko yanlılığı (Status-Quo Bias)
İnsanlar mevcut durumu tercih eder. Değişim çaba ister ve riskli gelir.

**Pazarlamada:** Geçiş sürtünmesini azalt, geçişi güvenli ve kolay hissettir: "Verilerini tek tıkla içe aktar", "Eski mağazandaki ürünleri Excel ile yükle".

### Varsayılan etkisi (Default Effect)
İnsanlar önceden seçilmiş seçeneği kabul etme eğilimindedir. Varsayılanlar güçlüdür.

**Pazarlamada:** Müşterinin seçmesini istediğin planı (ör. yıllık plan) sıralama, görsel vurgu ve gerçek veriye dayanan bir rozetle öne çıkar; ödeme ekranında önceden seçili getirme. Reklam Kurulu, bir planın veya ücretli ekin (üyelik, destek paketi, sigorta) önceden seçili sunulmasını yönlendirici arayüz saydı; ek ödeme doğuran her seçenek için tüketicinin açık onayı ayrıca alınır ve önceden seçili ek yüzünden alınan ödeme iade edilir. Ticari ileti onayı ve açık rıza kutuları boş gelir; Kurul kararlarına göre açık rıza kişinin bilinçli bir eylemiyle (opt-in) verilir (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 12 ve 13, `references/kvkk.md` bölüm 3). Deneme sonrası ücretli geçiş açıkça yazılır. Mevzuat bağlantıları için yukarıdaki dürüstlük testi.

### Seçim paradoksu (Paradox of Choice)
Çok fazla seçenek bunaltır ve felç eder. Daha az seçenek çoğu zaman daha çok karar demektir.

**Pazarlamada:** Seçenekleri sınırla. Üç paket yediden iyidir. Tek bir "çoğu kişi için en iyisi" önerisi yap. E-ticarette kategori sayfasında filtre ve "en çok tercih edilen" sıralaması işe yarar; sıralama ölçütü sayfada açıklanır.

### Hedef eğimi etkisi (Goal-Gradient Effect)
İnsanlar hedefe yaklaştıkça çabalarını artırır. İlerlemeyi görmek harekete geçirir.

**Pazarlamada:** İlerleme çubukları, tamamlanma yüzdeleri ve "neredeyse tamam" mesajları: "Ücretsiz kargoya 85 TL kaldı", "Profilin %80 tamam", sadakat kartında "2 kahve daha, sonraki bizden".

### Zirve-son kuralı (Peak-End Rule)
İnsanlar bir deneyimi ortalamasıyla değil, zirve anına (en iyi veya en kötü) ve sonuna göre değerlendirir.

**Pazarlamada:** Akılda kalan zirveler (sürpriz yükseltme, pakette el yazısı not, beklenmedik hızlı teslimat) ve güçlü sonlar (teşekkür sayfası, teslimat sonrası e-posta) tasarla. Kötü zirveyi de unutma: iade süreci deneyimin "sonu" olabilir.

### Zeigarnik etkisi (Zeigarnik Effect)
Bitmemiş işler zihni bitmişlerden daha çok meşgul eder. Açık döngüler gerilim yaratır.

**Pazarlamada:** "%80'i tamam" bitirmeye çeker. Yarım kalmış profiller, terk edilmiş sepetler ve merak bırakan son bu etkiyi kullanır.

### Pratfall etkisi (Pratfall Effect)
Yetkin kişiler küçük bir kusur gösterdiğinde daha sevimli hâle gelir. Kusursuzluk daha az inandırıcıdır.

**Pazarlamada:** Bir zayıflığı kabul etmek ("En ucuzu değiliz, ama…") güveni ve farklılaşmayı artırabilir. Yorumlarda birkaç olumsuz yorumun görünmesi tabloyu daha inandırıcı kılabilir.

### Bilgi laneti (Curse of Knowledge)
Bir şeyi öğrendikten sonra bilmemenin nasıl bir şey olduğunu hayal edemezsin. Uzmanlar basit anlatmakta zorlanır.

**Pazarlamada:** Ürün sana apaçık görünür, yeni gelen için kafa karıştırıcıdır. Metni, alanını tanımayan kişilerle test et.

### Zihinsel muhasebe (Mental Accounting)
Para birbirinin yerine geçebilse de insanlar parayı kaynağına veya kullanım amacına göre farklı "hesaplara" koyar.

**Pazarlamada:** Maliyeti olumlu bir zihinsel hesaba yerleştir. "Günde 30 TL", "ayda 900 TL" ile aynı tutardır ama farklı hissettirir. Türkiye'de taksit bu etkinin en yaygın biçimidir (bkz. Türkiye tablosu).

### Pişmanlıktan kaçınma (Regret Aversion)
Beklenen sonuç olumlu olsa bile insanlar pişmanlık doğurabilecek eylemlerden kaçınır.

**Pazarlamada:** Pişmanlık korkusunu doğrudan ele al: para iade garantisi, ücretsiz deneme, "taahhüt yok", kolay iade, kapıda ödeme. Yasal cayma hakkını kendi cömertliğin gibi sunma; garanti tasarımı için `pazarlama:teklif-tasarimi`.

### Sürü etkisi ve sosyal kanıt (Bandwagon Effect / Social Proof)
İnsanlar başkalarının yaptığını yapar. Popülerlik kalite ve güvenlik işareti verir.

**Pazarlamada:** Müşteri sayısı, yorumlar, müşteri logoları, puanlar ve "çok satan" işaretleri göster. Rakamlar güven yaratır. Türkiye'de pazaryeri puanı, Google yorumları ve uygulama mağazası puanı güçlü sosyal kanıttır. Her rakam gerçek ve belgeli olmalı. Kendi sitende yayınladığın ve reklamda kullandığın yorumlar satın alması doğrulanmış kişilerden gelmeli (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`); müşterinin adını ve fotoğrafını kullanmadan önce ayrıca açık rıza almak güvenli yoldur (`references/kvkk.md`). Bu bilgiler hukuki tavsiye değildir.

---

## Davranışı etkilemek ve ikna

Bu modeller müşterinin kararını dürüst yollarla etkilemeye yardım eder.

### Karşılıklılık ilkesi (Reciprocity)
İnsanlar iyiliğe karşılık vermek zorunda hisseder. Önce sen ver, insanlar karşılık vermek ister.

**Pazarlamada:** Ücretsiz içerik, ücretsiz araçlar ve cömert ücretsiz paketler karşılık verme isteği yaratır. Bir şey istemeden önce değer ver. Araç fikirleri için `pazarlama:ucretsiz-araclar`.

### Bağlılık ve tutarlılık (Commitment & Consistency)
İnsanlar bir şeye bağlandıktan sonra o bağlılıkla tutarlı kalmak ister.

**Pazarlamada:** Önce küçük bağlılıklar al (e-posta kaydı, ücretsiz deneme, favorilere ekleme). Bir adım atan kişinin sonraki adımı atması daha olasıdır.

### Otorite yanlılığı (Authority Bias)
İnsanlar uzmanlara ve otorite figürlerine güvenir. Belgeler ve uzmanlık güven yaratır.

**Pazarlamada:** Uzman onayları, sertifikalar, "basında biz" logoları ve düşünce liderliği içeriği kullan. Her belge ve "basında biz" logosu gerçek olmalı. Zorunlu ruhsat, izin veya kayıt belgesini rakiplerden üstünlük gibi sunma (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`). Sağlık, gıda takviyesi, finans ve sigorta gibi düzenlenmiş alanlarda Türkiye'de reklam ve uzman ya da "onaylı" iddiaları ciddi biçimde kısıtlıdır: reklamda doktor, eczacı veya sağlık kuruluşunun ürün için sağlık beyanında bulunduğu izlenimi verilemez, bir kurumun onayını gerçeğe aykırı iddia etmek her durumda haksızdır. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 5, 6 ve 7; sağlık beyanı içermeyen genel "uzman onaylı" ifadesinin sınırı gibi açık sorular için `references/teyit-gerekenler.md`, "Düzenlenmiş sektörlerde reklam". Kesin hüküm verme, bir hukukçuya yönlendir. Bu bilgiler hukuki tavsiye değildir.

### Sevme ve benzerlik (Liking / Similarity Bias)
İnsanlar sevdikleri ve kendilerine benzeyen kişilere "evet" der.

**Pazarlamada:** Kitlenin kendini bulduğu yüzler, kurucu hikâyeleri ve topluluk dili kullan. "Pazarlamacılar tarafından, pazarlamacılar için" benzerlik işareti verir. Etkileyici (influencer) iş birliğinde reklam olduğu açıkça belirtilir: `pazarlama:etkileyici-pazarlama`.

### Birlik ilkesi (Unity)
Ortak kimlik etki yaratır. "Bizden biri" güçlü bir histir.

**Pazarlamada:** Markayı müşterinin topluluğunun bir parçası olarak konumla: aynı meslek, aynı şehir, aynı hobi. Topluluğun kendi dilini ve paylaşılan değerlerini kullan.

### Kıtlık ve aciliyet (Scarcity / Urgency Heuristic)
Sınırlı bulunabilirlik algılanan değeri artırır. Kıtlık, istenen bir şey olduğu işaretini verir.

**Pazarlamada:** Sınırlı süreli teklifler, az stok uyarıları ve ayrıcalıklı erişim aciliyet yaratır. **Yalnız gerçekse kullan.** Türkiye'de sahte kıtlık ve sahte aciliyet açık bir mevzuat riskidir (bkz. dürüstlük testi). Dürüst aciliyet kurgusu için `pazarlama:teklif-tasarimi`.

### Kapıya ayak koyma tekniği (Foot-in-the-Door)
Küçük bir istekle başla, sonra büyüt. Küçük isteği kabul eden, büyüğünü de kabul etmeye yatkın olur.

**Pazarlamada:** Ücretsiz deneme → ücretli plan → yıllık plan → kurumsal plan. E-ticarette: bülten kaydı → ilk sipariş → sadakat programı. Her adım bir öncekinin üstüne kurulur.

### Yüze kapı çarpma tekniği (Door-in-the-Face)
Önce makul olmayan büyük bir istekle başla, sonra asıl istediğine geri çekil. Karşıtlık ikinci isteği makul gösterir.

**Pazarlamada:** Önce kurumsal fiyatı, sonra uygun fiyatlı başlangıç planını göster. Karşıtlık onu fırsat gibi hissettirir. Büyük seçenek gerçekten satılan bir seçenek olmalı.

### Kayıptan kaçınma ve Beklenti Kuramı (Loss Aversion / Prospect Theory)
Beklenti Kuramı'na göre kayıplar, eşdeğer kazançların verdiği hazdan kabaca iki kat daha acı verir. İnsanlar kazanmak için olduğundan daha çok kaybetmemek için çabalar.

**Pazarlamada:** Harekete geçmemenin kaybını anlat. "Kaçırma" çoğu zaman "kazanabilirsin"den güçlüdür. Kayıp gerçek olmalı: "Bu fiyat bir daha gelmez" ancak gerçekten öyleyse söylenir.

### Çapalama (Anchoring Effect)
İnsanların gördüğü ilk sayı sonraki yargılarını güçlü biçimde etkiler.

**Pazarlamada:** Önce yüksek fiyatı göster (önceki fiyat, rakip fiyatı, kurumsal paket) ve beklentiyi oraya çapala. Üstü çizili önceki fiyat gerçekten uygulanmış olmalı (`references/indirim-ve-fiyat.md`); rakip fiyatıyla karşılaştırma için `pazarlama:karsilastirma-sayfalari`.

### Tuzak etkisi (Decoy Effect)
Üçüncü ve daha zayıf bir seçenek eklemek, ilk iki seçenekten birini daha iyi gösterir.

**Pazarlamada:** Açıkça daha düşük değerli bir "tuzak" paket, tercih ettiğin paketi apaçık seçim gibi gösterir. Tuzak paket gerçekten satın alınabilir olmalı. Paket kurgusu için `pazarlama:fiyatlandirma`.

### Çerçeveleme etkisi (Framing Effect)
Bir şeyin nasıl sunulduğu nasıl algılandığını değiştirir. Aynı olgu, farklı çerçeve.

**Pazarlamada:** "%90 başarı" ile "%10 başarısızlık" aynıdır ama farklı hissettirir. Olumlu çerçevele; istatistiği ve araştırma sonucunu çarpıtma, kaynağını gösterebilmelisin.

### Karşıtlık etkisi (Contrast Effect)
Bir şey neyle karşılaştırıldığına göre farklı görünür.

**Pazarlamada:** "Öncesi" durumunu açıkça göster; "sonrası" ile karşıtlık iyileşmeyi canlı kılar. Öncesi ve sonrası gerçek ve temsil edici olmalı. Sağlık, güzellik ve zayıflama gibi düzenlenmiş alanlarda öncesi/sonrası iddiaları Türkiye'de ciddi biçimde kısıtlıdır: sağlık kuruluşlarında hasta görselleri ayrı kurallara (açık rıza, aynı çekim koşulları, zorunlu uyarı) bağlıdır, kozmetikte görsel ürünün sahip olmadığı bir etkiyi ima edemez. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 5 ve 6; açık sorular için `references/teyit-gerekenler.md`, "Düzenlenmiş sektörlerde reklam". Kesin hüküm verme, bir hukukçuya yönlendir. Bu bilgiler hukuki tavsiye değildir.

---

## Fiyat psikolojisi

Bu modeller insanların fiyatı nasıl algıladığını ve fiyata nasıl tepki verdiğini açıklar. Paket ve fiyat kararı için `pazarlama:fiyatlandirma`.

### Küsuratlı fiyat ve sol basamak etkisi (Charm Pricing / Left-Digit Effect)
9 ile biten fiyatlar bir sonraki yuvarlak sayıdan belirgin biçimde düşük görünür. 999 TL, 1.000 TL'den çok daha ucuz hissedilir.

**Pazarlamada:** Fiyata duyarlı ürünlerde ",90" veya "…99" sonları kullan; algıyı soldaki basamak belirler. Türkiye'de enflasyonla fiyatlar sık sık bir basamak atlar: 999 TL ile 1.000 TL arasındaki fark algıda 1 TL'den büyüktür; 999 TL'den 1.049 TL'ye zam da 50 TL'den büyük hissedilir. Eşiği aşacaksan değeri de görünür biçimde artır.

### Yuvarlak fiyat (akıcılık) etkisi (Rounded-Price / Fluency Effect)
Yuvarlak sayılar premium hissettirir ve işlenmesi kolaydır. Yuvarlak fiyat kalite, küsuratlı fiyat uygun fiyat işareti verir.

**Pazarlamada:** Premium ürünlerde yuvarlak fiyat (ayda 5.000 TL), fiyat odaklı ürünlerde küsuratlı fiyat (ayda 4.990 TL).

### 100 kuralı (Rule of 100)
Hangi biçim daha büyük bir sayı gösteriyorsa indirim o biçimde daha büyük görünür. 100'ün altındaki fiyatlarda yüzde, üstündekilerde tutar daha büyük sayıdır.

**Pazarlamada:** 80 TL'lik üründe "%20 indirim", "16 TL indirim"den güçlüdür. 2.500 TL'lik üründe "500 TL indirim", "%20 indirim"den güçlüdür. Türkiye'de birçok ürünün fiyatı 100 TL'nin üstünde olduğundan tutar indirimi sık sık daha güçlü görünür; küçük tutarlı ürünlerde yüzde daha iyidir. İndirim duyurusunda önceki fiyat ve kampanya tarihleri gerekir; "…'e varan indirim" gerçekten o orana ulaşan ürün içermelidir (`references/indirim-ve-fiyat.md`).

### Göreli fiyat: İyi-Daha İyi-En İyi (Price Relativity / Good-Better-Best)
İnsanlar fiyatı, sunulan seçeneklere göre değerlendirir. Ucuz ile pahalı arasındaki orta paket makul görünür.

**Pazarlamada:** Hedefin ortadaki paket olduğu üç paket kur. Pahalı paket ortayı makul gösterir, ucuz paket bir çapa sağlar.

### Zihinsel muhasebe: fiyat çerçevesi (Mental Accounting, Pricing)
Aynı fiyatı farklı çerçevelemek algıyı değiştirir.

**Pazarlamada:** "Günde 30 TL", "ayda 900 TL"den ucuz hissedilir. "Günde bir çay parası" gibi gündelik bir karşılaştırma gideri yeniden çerçeveler; karşılaştırma gerçek fiyata dayanmalı. Taksit, havale/EFT indirimi ve "peşin fiyatına taksit" Türkiye'deki tipik fiyat çerçeveleridir (bkz. Türkiye tablosu). Örnek rakamlar fikir vermek içindir; fiyatlar enflasyonla hızla eskir.

---

## Göreve özgü sorular

1. Tam olarak hangi davranışı etkilemeye çalışıyorsun (sepete ekleme, deneme başlatma, yıllık plana geçme)?
2. Müşteri senin pazarlamanla karşılaşmadan önce neye inanıyor?
3. Bu, yolculuğun hangi aşamasında (farkındalık → değerlendirme → karar)?
4. İstenen eylemi şu anda ne engelliyor?
5. Bunu gerçek müşterilerle test ettin mi?
6. Ekranda gösterdiğin sayılar (stok, izleyen kişi, satış, önceki fiyat, bitiş tarihi) hangi veriden geliyor?

---

## İlgili skill'ler

| Ne zaman devredilir | Skill |
|---|---|
| Psikolojiyi bir sayfanın dönüşümüne uygulamak | `pazarlama:donusum-optimizasyonu` |
| Psikoloji ilkeleriyle metin yazmak | `pazarlama:metin-yazarligi` |
| Fiyat düzeyi, paket yapısı, fiyat sayfası psikolojisi | `pazarlama:fiyatlandirma` |
| Teklif, bonus, garanti, dürüst aciliyet ve kıtlık | `pazarlama:teklif-tasarimi` |
| Açılır pencerelerde tetikleyiciler ve psikoloji | `pazarlama:acilir-pencereler` |
| Uygulama içi yükseltme ve deneme ekranı | `pazarlama:odeme-duvari` |
| İlk kullanımda hedef eğimi ve küçük bağlılıklar | `pazarlama:ilk-kullanim` |
| İptal akışı ve elde tutma | `pazarlama:abone-kaybi` |
| Müşterinin inançlarını ve dilini öğrenmek | `pazarlama:musteri-arastirmasi` |
| Psikolojik hipotezleri test etmek | `pazarlama:ab-testi` |
| Sahte aciliyet, önceki fiyat, yorumlar, abonelik, onay kutuları | `pazarlama:pazarlama-mevzuati` |

## Uyarlama notları

Evrensel bölümler (nasıl kullanılır, temel düşünme modelleri, alıcı psikolojisi, ikna ve etki, fiyat psikolojisi, tasarım ve uygulama modelleri, büyüme ve ölçekleme modelleri, hızlı başvuru, göreve özgü sorular, ilgili skill'ler) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu ve okunacak bölümleri eklendi; satır sınırı için temel düşünme, tasarım-uygulama ve büyüme modelleri `references/dusunme-modelleri.md`'ye taşındı. Türkiye için eklendi: dürüstlük testi, karanlık desenler ve dürüst karşılıkları tablosu (mevzuat yalnız `pazarlama-mevzuati` referans bağlantılarıyla), Türkiye'de sık görülen uygulamalar tablosu (taksit, ücretsiz kargo eşiği, "son 3 ürün", "şu an X kişi bakıyor", önceki fiyat, geri sayım, "zam gelmeden", yorumlar, "en çok satan", havale/EFT, kapıda ödeme, kampanya takvimi, deneme ve abonelik, sepet hatırlatması), cevap biçimi, gösterilen sayıların kaynağını soran altıncı soru. Değiştirilenler: dolar örnekleri TL'ye ve göreli ifadelere çevrildi (100 kuralı sayı karşılaştırması mantığıyla anlatıldı, Türkiye'de basamak eşiği eklendi); "sabah kahvesi" karşılaştırması "bir çay parası" oldu; varsayılan etkisindeki "abonelikte opt-out" önerisi onay kutuları boş gelir ve ek ürün sessizce eklenmez sınırıyla değiştirildi; otorite ve karşıtlık etkisine düzenlenmiş alan uyarısı, sosyal kanıta doğrulanmış yorum ve müşteri adı izni, çapalamaya önceki fiyat kuralı eklendi; kayıp-kazanç oranı orijinaldeki gibi Beklenti Kuramı'na bağlı bırakıldı, yeni istatistik eklenmedi. `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — marketing-psychology v2.0.3 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
