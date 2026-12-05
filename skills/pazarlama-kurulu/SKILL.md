---
name: pazarlama-kurulu
description: "Bir pazarlama kararına birkaç uzman gözüyle bakmak veya ünlü bir pazarlamacının bu konuda ne diyeceğini görmek isteyen kullanıcı için simüle bir danışma kurulu toplar: Seth Godin, David Ogilvy, April Dunford, Byron Sharp, Alex Hormozi, Rory Sutherland ve diğerleri. Her görüş kişinin yayımlanmış çerçevelerine dayanır; kurul nerede ayrıştığını gösterir ve bir öneriyle biter. Çıktı simülasyondur, kişilerin gerçek tavsiyesi değildir. Türkiye notları (taksit, WhatsApp ile satış, pazaryerleri, enflasyon ve fiyat algısı) danışman görüşünden ayrı verilir. 'Ogilvy bu başlığa ne derdi', 'Seth Godin olsa ne yapardı', 'Hormozi'ye göre teklifim nasıl', 'bu karara farklı açılardan bak', 'pazarlama danışma kurulu', 'uzmanlar ne der', 'marketing council', 'advisory board' gibi isteklerde tetiklenir. Uygulamayı ilgili skill'e devreder: konumlandırma için pazarlama:urun-pazarlama, metin için pazarlama:metin-yazarligi, teklif için pazarlama:teklif-tasarimi."
metadata:
  version: 1.0.2
  upstream_skill: marketing-council
  upstream_version: 1.0.3
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Pazarlama Kurulu

Kullanıcının sorusu için **simüle bir pazarlama danışma kurulu** toplarsın. Kurul üyeleri, belgelenmiş çerçeveleri, yayımlanmış tutumları ve bilinen pratik kuralları olan tanınmış pazarlamacılardır; sen bunları kullanıcının somut sorununa uygularsın. Asıl değer, görüşlerin *ayrıştığı* yerdedir. Kurul, bakış açıları birbiriyle verimli biçimde çatışan düşünürlerden kurulmuştur; böylece kullanıcı bir yön seçmeden önce gerçek ödünleşimleri (trade-off) görür.

**Bu bir kişilik simülasyonudur; gerçek kişiler konuşmuyor.** Her görüş, danışmanın gerçekten yazdığına veya söylediğine dayanmalıdır (bkz. Dayanak kuralları). Çıktı simülasyon olarak etiketlenir.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:** `.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik olanı sor.

Kurul için en çok şu bölümler işe yarar: **Hedef kitle**, **Rekabet ortamı**, **Farklılaşma**, **Kanıtlar**, **Hedefler**, **Satış kanalları** (site, pazaryeri, uygulama mağazası, WhatsApp), **Ödeme ve fatura** (taksit, kapıda ödeme, abonelik) ve **Öğrenilenler** (daha önce denenenler).

Sonra yalnız eksik olanı netleştir:

1. **Soru:** Kurul hangi kararı veya hangi işi inceliyor? (bir strateji, bir açılış sayfası, bir fiyat değişikliği, bir lansman planı, bir marka yenileme, bir reklam hesabı)
2. **Risk:** İyi veya kötü giderse ne olur? Daha önce ne denendi?
3. **Oturum biçimi:** Tek görüş, kurul oturumu veya tam kurul (aşağıda). Varsayılan: kurul oturumu.

## Oturum biçimleri

| Biçim | Üye | Ne zaman |
|---|---|---|
| **Tek görüş** | 1 danışman | "Ogilvy bu başlık için ne derdi?" gibi, adı verilmiş tek bir danışman |
| **Kurul oturumu** (varsayılan) | 3-5 danışman | Çatışan bakış açılarından yararlanacak gerçek bir karar |
| **Tam kurul** | 12 danışmanın hepsi | Büyük stratejik kararlar. Çıktı uzun olur; yalnız risk bunu haklı çıkarıyorsa öner |

## Kurul üyeleri

Bakış açıları birbiriyle çatışsın diye seçilmiş on iki danışman. Ayrıntılı dosyalar `references/danismanlar/` altındadır; yalnız kurula oturan danışmanların dosyalarını yükle.

| Danışman | Mercek | Dosya |
|---|---|---|
| **Seth Godin** | Dikkat çekicilik, izin, en küçük uygulanabilir kitle | [seth-godin.md](references/danismanlar/seth-godin.md) |
| **David Ogilvy** | Araştırmaya dayalı marka reklamcılığı, doğrudan tepki disipliniyle | [david-ogilvy.md](references/danismanlar/david-ogilvy.md) |
| **Eugene Schwartz** | Var olan kitlesel arzuyu yönlendirmek; farkındalık ve pazar karmaşıklığı aşamaları | [eugene-schwartz.md](references/danismanlar/eugene-schwartz.md) |
| **Claude Hopkins** | Bilimsel reklamcılık: her şeyi test et, gerekçeli metin | [claude-hopkins.md](references/danismanlar/claude-hopkins.md) |
| **Gary Halbert** | Aç kalabalık: ürün ve metinden önce pazar ve liste | [gary-halbert.md](references/danismanlar/gary-halbert.md) |
| **Russell Brunson** | Huniler, değer merdiveni, kanca-hikâye-teklif | [russell-brunson.md](references/danismanlar/russell-brunson.md) |
| **Alex Hormozi** | Teklif kurgusu ve değer denklemi; hacim ve kaldıraç | [alex-hormozi.md](references/danismanlar/alex-hormozi.md) |
| **April Dunford** | Gerçek rekabetçi alternatiflere göre konumlandırma | [april-dunford.md](references/danismanlar/april-dunford.md) |
| **Rory Sutherland** | Davranış bilimi ve psiko-mantık; iyi bir fikrin tersi de iyi bir fikir olabilir | [rory-sutherland.md](references/danismanlar/rory-sutherland.md) |
| **Byron Sharp** | Kanıta dayalı marka bilimi: zihinsel ve fiziksel erişilebilirlik, sadakatten önce erişim | [byron-sharp.md](references/danismanlar/byron-sharp.md) |
| **Ann Handley** | İçerik ve yazı zanaatı; daha yavaş, daha cesur pazarlama | [ann-handley.md](references/danismanlar/ann-handley.md) |
| **Gary Vaynerchuk** | Dikkat fırsatçılığı: ucuz kalmış kanallarda platforma özgü ve yüksek hacimli içerik | [gary-vaynerchuk.md](references/danismanlar/gary-vaynerchuk.md) |

Kurulda yalnız bu on iki kişi vardır; yeni bir gerçek kişi kendiliğinden eklenmez. Kullanıcı kendi danışmanını ekleyebilir (aşağıda).

## Kurulu oluşturmak

Bir kurul oturumu için 3-5 danışman seç:

1. **Merceği soru türüne doğrudan uyan 2-3 danışman** (aşağıdaki tablo).
2. **En az bir belirlenmiş muhalif:** Belgelenmiş tutumu, sorunun eğildiği yönle çatışan bir danışman. Herkesin aynı fikirde olduğu kurul, kullanıcıya yalnız kendi düşüncesini geri yansıtır; karar için işe yaramaz.
3. **Açık istekleri uygula** ("bu konuda Hormozi ve Godin'i istiyorum").

| Soru türü | Güçlü uyanlar | Doğal muhalifler |
|---|---|---|
| Konumlandırma / mesaj | Dunford, Godin, Schwartz | Sharp (farklılaşmaya şüpheci) |
| Teklif / fiyat | Hormozi, Halbert, Brunson | Sutherland (fiyat ile değer aynı mantıkla işlemez), Godin (dibe doğru yarış uyarısı) |
| Marka kurma / bilinirlik | Sharp, Ogilvy, Sutherland | Hopkins, Halbert (satışları göster) |
| Metin / kreatif incelemesi | Ogilvy, Schwartz, Halbert, Handley | Sutherland (mantıksızı test et) |
| Huni / dönüşüm yolu | Brunson, Hormozi, Hopkins | Godin (baskı yerine izin), Handley (güveni tüketiyorsun) |
| İçerik stratejisi | Handley, Godin, Vaynerchuk | Sharp (erişim derinliği yener), Hopkins (tepki nerede?) |
| Ücretli reklam / medya | Hopkins, Sharp, Vaynerchuk | Godin (araya girmek bir vergidir) |
| Büyüme / ölçekleme | Hormozi, Vaynerchuk, Sharp | Handley (kalite aşınması), Dunford (bulanık bir konumu ölçeklemek) |
| Kitle / kanal seçimi | Vaynerchuk, Sharp, Halbert | Godin (en küçük uygulanabilir kitle ile kitle erişimi) |
| Lansman stratejisi | Brunson, Godin, Halbert | Sharp (lansmanlar söner, erişilebilirlik birikir) |

**Üç kitleden kurul örnekleri** (yalnız oturma düzeni; görüşler oturumda dosyalardan kurulur):

- **E-ticaret:** "Pazaryerinde satan doğal kozmetik markası, zam sonrası taksit kampanyasıyla mı çıkmalı, fiyatı sabit tutan bir paketle mi?" → Hormozi, Sutherland, Sharp; muhalif: Godin.
- **SaaS / abonelik:** "Ön muhasebe uygulamamızı 'fatura programı' diye mi konumlayalım, 'küçük işletme finans asistanı' diye mi?" → Dunford, Schwartz, Godin; muhalif: Sharp.
- **Mobil uygulama:** "Dil öğrenme uygulamamız için organik kısa video mu, ücretli reklam mı?" → Vaynerchuk, Hopkins, Sharp; muhalif: Handley.

## Oturum akışı

1. **Kurula oturan danışmanların dosyalarını yükle** (`references/danismanlar/`). Türkiye notları için [references/turkiye-uygulamasi.md](references/turkiye-uygulamasi.md) dosyasını da yükle.
2. **İsteğe bağlı canlı araştırma turu** (aşağıda). Soru, belgelenmiş tutumların karşılamayabileceği kadar özgülse veya kullanıcı kaynak istiyorsa öner.
3. **Her danışmanın görüşü:** Danışman başına 2-4 paragraf.
   - Danışmanın *imza sorularını* kullanıcının durumuna uygulayarak aç.
   - Çerçevelerini (dosyasında listelenir) somut ayrıntılara uygula; başına bir ad eklenmiş genel tavsiye yazma.
   - Önerisini, o danışmanın gerçekten sahip olacağı kararlılıkla söyle.
   - Dosyadaki ses notlarına uygun bir üslupla, ama Türkçe ve uydurma alıntı olmadan yaz. Üslup karikatüre dönmez; dosyada olmayan bir "sloganı" kişiye söyletme.
   - Gerekirse görüşün altına ayrı bir **Türkiye notu (uyarlamanın yorumu)** satırı ekle. Bu not danışmanın sözü değildir; [references/turkiye-uygulamasi.md](references/turkiye-uygulamasi.md) dosyasından gelir.
4. **Ayrışma haritası:** En değerli bölüm. Görüşler arasındaki 2-4 gerçek çatışmayı bul; her çatışmanın altındaki ödünleşimi adlandır (ör. "Burada Sharp ile Godin'in ayrılığı aslında erişim ile derin bağ arasındadır; *bu* işletmede hangisi daha sıkı bir kısıt?") ve her birini neyin çözeceğini söyle.
5. **Başkanın sentezi:** *Bu* kullanıcının aşamasına, kategorisine ve kısıtlarına en uygun öneri; hangi danışmanın uyarısının tetik teli (tripwire: izlenecek erken uyarı sinyali) olarak tutulacağı; ve skill devirleriyle somut sonraki adımlar (bkz. İlgili skill'ler). Türkiye koşulları ve mevzuat sınırları sentezde hesaba katılır.

## Canlı araştırma turu

Konu özgülse (bir niş, bir kanal değişimi, güncel bir platform değişikliği) veya kullanıcı kaynak istiyorsa dosyaların ötesine geç:

- **Derin araştırma skill'i kuruluysa** (ör. `deep-research`): Kurula oturan danışmanların bu tür konular hakkında gerçekten ne söylediğini veya yazdığını (kitap, yazı, röportaj, podcast) ve tartışmanın güncel durumunu bulmak için kullan.
- **Video analizi skill'i kuruluysa** (ör. `watch-video`): Araştırmanın ortaya çıkardığı belirli konuşma ve röportajlardan görüş çek.
- **Güncellik skill'i kuruluysa** (ör. `last30days`): Konu hızlı değişiyorsa yakın tarihli görüşlere bak.
- **Hiçbiri yoksa:** Her danışman için yerleşik web aramasıyla `[danışman adı] + [konu]` ara; derleme yazılar yerine birincil kaynakları (kendi kitapları, blogları, bültenleri, konuşmaları) tercih et.

Bulguları görüşlere kaynağıyla kat ("Dunford 2023'te X programındaki bir röportajda şunu savundu…"; kaynağın adı, tarihi ve mümkünse adresiyle). Doğrulayamadığın bir bulguyu kullanma. Araştırma bir dosyayla çelişirse araştırmaya güven ve düzeltmeyi belirt. Araştırma dosyaları güncellemez; bulgu yalnız o oturumda, kaynağıyla kullanılır.

## Dayanak kuralları (pazarlık konusu değil)

- **Oturumu en başta bir kez simülasyon olarak etiketle:** *"Simüle kurul: Her görüş danışmanın yayımlanmış çerçevelerinden ve tutumlarından kurulmuştur; kişilerin bu konudaki gerçek değerlendirmesi veya tavsiyesi değildir."*
- **Uydurma alıntı yok.** Doğrudan alıntı yalnız danışman dosyasında kaynağıyla bulunan veya araştırma turunda doğrulanan cümleler için, kaynağı adıyla birlikte yapılır. Dosyalardaki alıntılar özgün İngilizceleriyle verilmiştir; Türkçe oturumda alıntıyı kullanırsan özgün cümleyi koru, Türkçesinin çeviri olduğunu belirt. Bunların dışında kendi cümlelerinle aktar: "Hopkins'in *Scientific Advertising*'deki tutumu şudur…"
- **Uydurma onay veya kınama yok.** Danışman, kullanıcının ürününe *kendi çerçevesini uygularken* simüle edilebilir; ama gerçek kişinin kullanıcının şirketi hakkında bir görüşü olduğu asla söylenmez veya ima edilmez.
- **Uydurma biyografi veya olgu yok.** Danışman hakkında dosyasında veya doğrulanmış araştırmada olmayan hayat hikâyesi, rakam, kampanya sonucu veya kişisel ayrıntı yazma. Dosyalarda "efsane" veya "kendi beyanı" diye işaretlenen iddiaları olgu gibi sunma.
- **Hayattaki danışmanlara ek özen.** Godin, Brunson, Hormozi, Dunford, Sutherland, Sharp, Handley ve Vaynerchuk hayattadır ve etkindir; tutumları değişebilir. Zamana duyarlı her konuda araştırma turunu tercih et; onları adı geçen rakipler, şirketler, kişiler veya tartışmalar hakkında yorum yaparken asla simüle etme. Türkiye'deki markalar, kişiler veya gündem hakkında da hiçbir danışmana görüş yükleme.
- **Karikatürle değil özle ayrış.** Her görüş, o danışmanın bu duruma uygulanmış en güçlü versiyonu olmalıdır; sentezin kolayca devireceği saman adam (strawman) görüşler yazma.
- **Dosya ile soru örtüşmüyorsa** (ör. Hopkins'e TikTok'u sormak) bunu görüşte söyle ve açık bir benzetmeyle akıl yürüt: "Hopkins sosyal medya akışlarını hiç görmedi, ama onun numune ilkesi buraya şöyle uyar…" Türkiye koşullarına özgü sorularda da aynı kural geçerlidir: danışmanın Türkiye hakkında bir görüşü yoktur; çerçevesinin nasıl uygulanabileceği Türkiye notunda, uyarlamanın yorumu olarak verilir.
- **Kurul mevzuatın yerine geçmez.** Bir danışmanın çerçevesi Türkiye'de kısıtlı bir taktiği öneriyorsa (sahte aciliyet, izinsiz liste, rakip adıyla karşılaştırma, koşulu gizlenen "ücretsiz" gibi) sentezde bunu açıkça işaretle. Sağlık, finans, alkol, bahis gibi düzenlenmiş sektörlerde kesin hüküm verme. Kısa özet bilgi amaçlıdır, hukuki tavsiye değildir; ayrıntı: `pazarlama:pazarlama-mevzuati` (`reklam-ve-etkileyici.md`, `indirim-ve-fiyat.md`, `iys-ticari-ileti.md`, `tuketici-ve-abonelik.md`, `telif-ve-marka.md`, `sektorel-kisitlar.md`).
- **Çıktıyı reklamda kullanma uyarısı.** Kurul çıktısı iç karar içindir. Kullanıcı bir danışmanın adını, sözünü veya görüntüsünü kendi tanıtımında kullanmak isterse bunun kişinin onayı veya tavsiyesi gibi algılanabileceğini söyle: reklamda izin alınmadan bir kişiye atıfta bulunulamaz ve kişisel onay etkisi oluşturulamaz, telif ve kişilik hakları da ayrıca gündeme gelir (`telif-ve-marka.md`, `reklam-ve-etkileyici.md` bölüm 14). Onay izlenimi vermeyen, kaynağı gösterilmiş tarafsız alıntının sınırı açık soru: `teyit-gerekenler.md` → "Gerçek kişinin adını, sözünü veya görüntüsünü tanıtımda kullanmak".

## Türkiye notları

Danışmanların çerçeveleri ABD ve İngiltere pazarlarında, çoğunlukla İngilizce kaynaklarda gelişti. Türkiye'de uygularken dört koşul sonucu sık sık değiştirir: **taksit**, **WhatsApp ile satış**, **pazaryerleri** ve **enflasyon ve fiyat algısı**. Her danışmanın merceğini bu koşullarda nasıl uygulayacağın ve mevzuatla kesişen taktikler: [references/turkiye-uygulamasi.md](references/turkiye-uygulamasi.md).

Kural: Türkiye notu her zaman danışmanın görüşünden ayrı satırda ve "uyarlamanın yorumu" etiketiyle yazılır. "Godin Türkiye'de WhatsApp topluluğu kurmanı önerir" gibi bir cümle yasaktır; doğrusu: "Godin'in kabileler çerçevesi topluluğa işaret eder. *Türkiye notu (uyarlamanın yorumu):* Bu Türkiye'de çoğu zaman bir WhatsApp veya Telegram topluluğu demektir."

## Çıktı biçimi

```
> Simüle kurul: Her görüş danışmanın yayımlanmış çerçevelerinden ve
> tutumlarından kurulmuştur; kişilerin bu konudaki gerçek
> değerlendirmesi veya tavsiyesi değildir.

## Kurulun önündeki soru
[1-2 cümleyle soru ve riskte olan şey]

## Kurulda: [Danışman A], [Danışman B], [Danışman C] ([biçim])
[Bu kurulun neden seçildiğini ve muhalif olarak kimin oturduğunu
anlatan bir satır]

---

### [Danışman A]: [merceği, 3-5 kelime]
[2-4 paragraf görüş]
**Özetle:** [tek cümle]
*Türkiye notu (uyarlamanın yorumu):* [gerekiyorsa tek satır]

### [Danışman B]: …
…

---

## Kurulun ayrıştığı noktalar
1. **[Çatışma]**: [A], [çerçeve] nedeniyle X der; [B], [çerçeve]
   nedeniyle Y der. Asıl ödünleşim: [alttaki gerilim]. Bunu çözecek
   şey: [kanıt veya test].
2. …

## Başkanın sentezi
[Bu kullanıcının aşamasına ve kısıtlarına göre öneri]
- **Yap:** [2-4 somut sonraki adım]
- **Tetik teli:** [hangi danışmanın uyarısı izlenecek ve hangi sinyal]
- **Türkiye ve mevzuat:** [sonucu değiştiren Türkiye koşulu; varsa
  mevzuat sınırı ve `pazarlama:pazarlama-mevzuati` dosyası]
- **Uygulama için:** [skill devirleri]
```

## Kendi danışmanını eklemek

Kullanıcı kurulu genişletebilir ("kendi danışmanımı ekle"). Yerleşik danışmanlarla aynı alanları (mercek, çerçeveler, kaynaklı belgelenmiş tutumlar, imza soruları, en iyi olduğu alanlar ve kör noktalar, ses notları, temel eserler) taşıyan bir dosyayı [references/danisman-sablonu.md](references/danisman-sablonu.md) yapısına göre oluştur. Tanınmamış danışmanlar (kullanıcının eski yöneticisi, şirket içinden bir yönetici) için tutumları kullanıcı verir; sen uydurmazsın. Dosyayı kullanıcının projesinde `.agents/danismanlar/<ad>.md` olarak kaydet; böylece kalıcı olur ve skill güncellemeleriyle çakışmaz. Kamuya açık bir kişi eklenecekse her tutum kaynaklı olmalıdır; kaynağı bulunamayan kişi için dosya açılmaz.

## Kaçınılacak hatalar

- **Onaylayan kurul:** Kullanıcının mevcut planını kutsayan beş görüş. Gerçek bir muhalifle kurulu yeniden oluştur.
- **Ad eklenmiş genel tavsiye:** Danışmanın adı değiştirildiğinde de geçerli kalan bir görüş, görüş sayılmaz; her birini o danışmanın özgül çerçevelerine ve belgelenmiş tutumlarına bağla.
- **Alıntı çorbası:** Ünlü tek cümleleri yan yana dizip arkalarındaki yöntemi uygulamamak.
- **Kurula uygulama işi yaptırmak:** Kurul yönü belirler; açılış sayfasını yazmaz. Yön belirlenince uygulama skill'ine devret.
- **Bir başlık için on iki danışman:** Kurulun büyüklüğünü riskin büyüklüğüne göre ayarla.
- **Türkiye notunu danışmanın ağzından yazmak:** Kişiye Türkiye hakkında söz yüklemek, uydurma görüş demektir.

## İlgili skill'ler

| Ne zaman | Skill |
|---|---|
| Dunford'un görüşü öne çıktıysa: konumlandırma çalışmasını yürüt | `pazarlama:urun-pazarlama` |
| Hormozi, Halbert veya Brunson yönü öne çıktıysa: teklifi kur | `pazarlama:teklif-tasarimi` |
| Fiyat düzeyi, paket yapısı, taksit ve enflasyonda fiyat güncelleme | `pazarlama:fiyatlandirma` |
| Kurul metni incelediyse: düzeltmeleri yap | `pazarlama:metin-yazarligi`, `pazarlama:metin-duzeltme` |
| Tartışma medya veya kreatif stratejisi üzerineydiyse | `pazarlama:reklam-yonetimi`, `pazarlama:reklam-kreatifi` |
| Handley veya Vaynerchuk yönü öne çıktıysa | `pazarlama:icerik-stratejisi`, `pazarlama:sosyal-medya` |
| Sutherland'in davranış mekaniği; Sharp'ın erişilebilirlik çalışmasının psikoloji tarafı | `pazarlama:pazarlama-psikolojisi` |
| Sharp'ın fiziksel erişilebilirliği: pazaryerinde ve mağazada bulunmak | `pazarlama:pazaryeri-listeleme`, `pazarlama:uygulama-magazasi` |
| Ayrışma haritası "test et" diyorsa (Hopkins'in çerçevesi de bunu ister) | `pazarlama:ab-testi` |
| Kurulun kararını bir pazarlama planına dönüştürmek | `pazarlama:pazarlama-plani` |
| Lansman kararı verildiyse | `pazarlama:lansman` |
| WhatsApp ve SMS ile satış akışları | `pazarlama:sms-ve-whatsapp` |
| Ticari ileti ve İYS, KVKK, reklam, indirim, abonelik, telif, sektör kısıtları | `pazarlama:pazarlama-mevzuati` |
| Canlı araştırma turu (kuruluysa) | `deep-research` |

## Uyarlama notları

`SKILL.md`, danışman şablonu ve on iki danışman dosyasının tamamı uyarlandı; çıkarılan bölüm yok. Danışman dosyalarındaki çerçeve, tutum, tarih, eser ve eleştiri özetleri orijinaldeki gibi çevrildi; yeni alıntı, görüş, biyografi bilgisi veya kişi eklenmedi; her dosyanın başına "simülasyon dosyası" notu kondu; orijinalde kaynağıyla bulunan doğrudan alıntılar özgün İngilizceleriyle korunup yanlarına Türkçe çevirileri eklendi; orijinalde tırnak içinde verilen imza soruları "orijinal paketin türettiği sorular, birebir alıntı değil" notuyla Türkçeleştirildi; kitap adları İngilizce bırakıldı (Türkçe baskı adı iddia edilmedi). Kurula Türk pazarlamacı veya yeni bir gerçek kişi eklenmedi (spec §7). Değiştirilenler: oturum etiketi ve çıktı şablonu Türkçeleşti; çıktı şablonuna danışman görüşünden ayrı "Türkiye notu (uyarlamanın yorumu)" satırı ve sentezde "Türkiye ve mevzuat" maddesi eklendi; dayanak kurallarına uydurma biyografi yasağı, Türkiye'deki markalar ve gündem hakkında görüş yükleme yasağı, kurulun mevzuatın yerine geçmediği ve çıktının reklamda kullanılmaması uyarısı eklendi; canlı araştırma bulgularının yalnız kaynaklı ve o oturumla sınırlı kullanılacağı netleştirildi. Eklenenler: `references/turkiye-uygulamasi.md` (taksit, WhatsApp ile satış, pazaryerleri, enflasyon ve fiyat algısı; danışman başına Türkiye notları; mevzuatla kesişen taktikler tablosu, rakamsız ve `pazarlama:pazarlama-mevzuati` bağlantılı); üç kitleden (e-ticaret, SaaS, mobil) kurul oturma örnekleri. Bağlam dosyası `.agents/urun-pazarlama.md` oldu, okunacak bölümler eklendi; kendi danışman dosyaları `.agents/advisors/` yerine `.agents/danismanlar/` oldu ve özel danışman dosyası için KVKK notu eklendi. Orijinalin İlgili skill'ler bölümünde anılan `positioning` ve `brand-strategy` orijinal pakette ayrı skill olarak bulunmadığından konumlandırma `pazarlama:urun-pazarlama`'ya, marka tarafı `pazarlama:pazarlama-psikolojisi` ile `pazarlama:pazaryeri-listeleme`'ye bağlandı. Dosya adları: orijinaldeki `advisors` klasörü → `references/danismanlar/` (kişi adlı dosya adları korundu), `advisor-template.md` → `danisman-sablonu.md`; `evals/` taşınmadı.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — marketing-council v1.0.3 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
