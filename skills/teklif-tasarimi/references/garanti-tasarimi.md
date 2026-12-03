# Garanti Tasarımı

Garanti, *ulaşma olasılığına inancı* doğrudan artırır (müşteri şöyle düşünür: "emin olmasalar bunu vermezlerdi") ve *çaba ve fedakârlığı* azaltır (daha az duygusal risk). Teklif tasarımındaki en güçlü kaldıraçlardan biridir.

Yanlış garanti, hiç garanti olmamasından daha çok zarar verir. İş modeline uyan türü seç.

## Önce Türkiye'deki zemin

Garanti tasarlamadan önce şu üç noktayı bil. Her biri kısa özettir; kaynak ve ayrıntı `pazarlama:pazarlama-mevzuati` referanslarındadır. Bu bilgiler hukuki tavsiye değildir.

- **Yasal cayma hakkı bir garanti değildir, zemindir.** İnternetten, telefonla veya uygulamadan satışta tüketicinin gerekçe göstermeden cayma hakkı vardır. Ticari garantin bu hakkın altında kalamaz; yasal hakkı "size özel iade garantisi" gibi fazladan bir avantaj olarak da sunamazsın. Garantinin satış gücü, yasanın verdiğinin *ötesine* geçtiği kısımdadır (daha uzun süre, sonuca bağlı iade, iade kargosunu kapıdan alma gibi). → `references/tuketici-ve-abonelik.md`, `references/reklam-ve-etkileyici.md`
- **"İade yok" her yerde kurulamaz.** Tüketiciye satışta "iade yok" ancak yasal cayma istisnalarından birine giren durumlarda (anında teslim edilen dijital içerik, tüketicinin onayıyla ifasına başlanan hizmet, kişiye özel üretilen ürün gibi) ve tüketici bu konuda doğru bilgilendirildiyse mümkündür. → `references/tuketici-ve-abonelik.md`
- **Uygulama içi satın almada iadeyi mağaza yönetir.** App Store ve Google Play üzerinden satılan abonelikte mağazanın sunmadığı bir iade sözünü uygulama metnine yazma. → `references/tuketici-ve-abonelik.md`

İşletmelere (B2B) satışta belirleyici olan alımın amacıdır: işi için satın alan şirket, şahıs işletmesi veya serbest meslek sahibi kural olarak tüketici sayılmaz. Karma amaçlı alımlar hâlâ belirsizdir; müşterinin tüketici olup olmadığı belirsizse tüketici kurallarına göre davran (`references/tuketici-ve-abonelik.md` bölüm 15, `references/teyit-gerekenler.md`).

**Ad seçimi:** Türkçede "garanti" kelimesi ürünün arızaya karşı garantisi (garanti belgesi) anlamında da kullanılır. Teklifte karışıklık olmasın diye "para iade garantisi", "memnuniyet garantisi", "sonuç garantisi", "teslim süresi garantisi" gibi neyi garanti ettiğini söyleyen adlar kullan.

---

## Sekiz garanti türü

| Tür | Ne vaat eder | Ne zaman işe yarar | Ne zaman geri teper |
|---|---|---|---|
| 1. **Koşulsuz para iadesi** | "Belirli bir süre içinde soru sorulmadan iade" | Düşük tutarlı dijital ürün, güveni yüksek kitle | Yüksek tutarlı, emek yoğun işlerde iade riski marjı yer |
| 2. **Koşullu para iadesi** | "X'i tamamlar ve yine Y'yi görmezsen iade" | Emek isteyen kurs ve programlar | Bilinçli müşteri; herkesin önünde uygulaması zorlaşır |
| 3. **Paradan fazlası** | "İşe yaramazsa tam iade ve üstüne belirli bir tutar" | Teslimattan emin, marjı geniş işler | Başarısız olursan; birkaç başarısızlık herkesin önünde patlar |
| 4. **Hizmet düzeyi (SLA)** | "X'i Y tarihine kadar teslim etmezsek paran iade" | Paketlenmiş hizmet, ajans işi | Ölçemeyeceğin belirsiz hizmet düzeyleri |
| 5. **Performansa bağlı** | "Yalnız X olunca öde" (gelir paylaşımı, sonuca göre ücret) | Bilinçli B2B müşteri, teslimattan çok emin olduğun işler | Uzun döngüler, neye bağlanacağı belirsiz sonuçlar |
| 6. **Garantisiz duruş** | "İade yok. İstediğinden emin ol." | Premium kitle, olgun müşteri; Türkiye'de yalnız yasal istisnalar içinde veya işletmelere satışta | Kafası karışık veya ilk kez alan müşteri; soğuk okunur |
| 7. **Sonuç ya da uzatma** | "Y tarihine kadar X'i alamazsan ücretsiz devam ediyoruz" | Koçluk, süresi uzatılabilen hizmetler | Ucu açık maliyet; dikkatle seç |
| 8. **Karşılaştırma garantisi** | "[Rakibin] sonucunu geçemezsek iade" | İnandırıcı biçimde karşılaştırabildiğinde | Rakibi temiz ölçemediğinde; rakibi adıyla anmak karşılaştırmalı reklam kurallarına takılabilir (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`; hukuki tavsiye değildir) |

---

## Doğru olanı seçmek

Karar ağacı:

1. **Müşterinin algıladığı en büyük risk ne?**
   - "Ya işe yaramazsa?" → para iadesi ailesi (1, 2, 3)
   - "Ya zamanında teslim etmezseniz?" → hizmet düzeyi (4)
   - "Ya ödeyip sonuç alamazsam?" → performansa bağlı (5) veya sonuç ya da uzatma (7)
   - "Bu gerçek mi, dolandırıcılık mı?" → karşılaştırma veya somutluğa dayalı (8); e-ticarette kapıda ödeme ve şeffaf iade süreci de bu korkuyu azaltır

2. **İadeye ne kadar dayanabilirsin?**
   - Ölçekte iadeyi kaldırabilirsin → koşulsuz (1)
   - İade isteyeni elemen gerekiyor → koşullu (2)
   - Üstüne bonus ekleyecek kadar eminsin → paradan fazlası (3)
   - İadeyi hiç kaldıramıyorsun → yasal sınırlar içinde garantisiz duruş (6) veya garanti yok + güçlü kanıt

3. **Müşterinin bilinç düzeyi ne?**
   - Premium / olgun müşteri → garantisiz duruş işe yarayabilir; "iade yapmıyoruz" özgüven gibi okunur
   - Kategoriyle ilk kez tanışan müşteri → güçlü iade garantisi; denemek için izne ihtiyacı var
   - Bilinçli B2B müşteri → hizmet düzeyi veya performansa bağlı; ticari şartlar bekler

4. **Sonuç ne kadar ölçülebilir?**
   - Net ve ölçülebilir → performansa bağlı, karşılaştırma veya sonuç ya da uzatma
   - Bulanık / öznel → tamamlama koşullu para iadesi ailesi (işi yaptın mı?)

---

## İş türüne göre örnekler

### Kurs / dönemli grup

**Güçlü:** "Altı modülü 60 gün içinde bitir, son ödevi teslim et; [somut sonuç]'a ulaşmadıysan tamamını iade ediyoruz." Emeğe bağlı, sonuç net.

**Zayıf:** "%100 para iade garantisi." Koşul olmayınca hiç emek vermeyen müşteri için iade mıknatısı olur.

Not: Kursa başlandığında cayma hakkı istisnasına dayanacaksan cayma hakkının kullanılamayacağını ön bilgilendirmede bildirmen, tüketicinin "hizmete hemen başlansın" onayını almak ve kaydetmek gerekir; onayın biçimi mevzuatta tarif edilmediği için ayrı ve işaretsiz bir onay güvenli yoldur (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 5; hukuki tavsiye değildir).

### Koçluk / danışmanlık

**Güçlü:** "İlk iki görüşmeden sonra bu çalışmanın sonuç vermeyeceğini düşünürsen işi bitiririz, kullanılmayan tutarı iade ederiz." Yolun ortasındaki çıkış kapısı güven kurar.

**Zayıf:** "Memnuniyet garantili." Hiçbir şey ifade etmez.

### Paketlenmiş hizmet / ajans

**Güçlü:** "İlk ay ücretli pilottur. Sonunda [somut kilometre taşı]'nı görmezsen ikinci ayı ödemezsin ve iyi şartlarda ayrılırız." Net kapı, net çıkış.

**Zayıf:** "Memnun kalana kadar çalışırız." Ucu açık maliyet. Yapma.

### Yüksek tutarlı dijital ürün (topluluk, mastermind)

**Güçlü (premium kitle):** "Başvuru süreci titiz, çünkü değer gerçek. Emin değilsen henüz başvurma." Başvuru ve seçim süreci garanti yerine geçer. Tüketiciye satıyorsan "iade yok" demeden önce yasal istisna kapsamında olup olmadığını kontrol et.

**Zayıf (premium kitle):** Sıradan bir iade süresi. Ucuz durur.

### Düşük tutarlı dijital ürün (şablon, hesap tablosu, rehber)

**Güçlü:** Yasal zorunluluk olmasa bile kısa bir koşulsuz iade süresi. İşlem çıtası basittir: "Aldım, baktım, istemedim." Koşulsuz olan uyar. Anında teslim edilen dijital içerikte cayma hakkı istisnasına girebilirsin; gönüllü iade sunmak bu durumda gerçekten bir avantajdır.

**Zayıf:** Hiç garanti yok. Bu fiyat için müşterinin riski fazla yüksek.

### E-ticaret

**Güçlü:** Yasal iade hakkını avantaj diye değil bilgi olarak yazmak, avantajı yasanın ötesinde kurmak: "Kullandıktan sonra bile cildine uymazsa iade al", "İade kargosunu kapından alıyoruz", "Bedeni olmazsa değişim kargosu bizden".

**Zayıf:** Yasanın zaten verdiği iade hakkını "ücretsiz iade yalnız bizde" diye ayrıcalık gibi sunmak.

### SaaS

**Güçlü:** Ücretsiz deneme *ya da* yıllık peşin ödemede ilk dönem içinde tam iade. Mutsuz kullanıcıyı kilitlemeden sürtünmeyi azaltır.

**Zayıf:** Tek başına "istediğin zaman iptal et". Bu garanti değil, standart SaaS şartıdır; Türkiye'de iptalin kayıt kadar kolay olması zaten beklenir (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`; hukuki tavsiye değildir).

### Mobil uygulama

**Güçlü:** Mağazanın deneme ve iade akışını açıkça anlatmak ("Deneme bitmeden bir gün önce hatırlatırız, iptal mağaza ayarlarından iki dokunuşla"). Garantiyi para iadesi yerine şeffaflık üzerine kur.

**Zayıf:** Mağazanın sunmadığı bir "koşulsuz iade" vaadi.

### Doğrudan tepki / ücretli trafik

**Güçlü:** Paradan fazlasını geri verme veya benzeri güçlü risk tersine çevirme. Doğrudan tepki müşterisi riski üstlenen teklifler bekler.

**Zayıf:** Sıradan bir iade süresi. Akıştaki diğer reklamlardan ayrışmaz.

---

## Garanti metnini yazmak

Garanti metni önemlidir. İşe yarayan kalıplar:

**Somut şartlar:**
> Programın ilk 4 haftasını tamamladıktan sonra elde ettiğin tek bir somut iş sonucunu gösteremiyorsan bize yaz, tamamını iade edelim.

**Kendinden emin ton:**
> Bunun işe yaradığını biliyoruz. Senin için yaramazsa paranı istemiyoruz.

**Tuhaflığı kabul et:**
> Garantiler biraz itici gelir, biliyoruz. Yine de bizimki şu: 1-3. modüllerdeki işi yapar ve anlamlı bir ilerleme görmezsen iade ediyoruz.

**İşe yaramayan kalıplar:**

- "%100 memnuniyet garantisi!": genel, güven vermez
- "Ömür boyu garanti": şartsız bir şey ifade etmez; kimin ömrü ve neyi kapsadığı yazılmayan "ömür boyu" vaadi Reklam Kurulu kararlarında yanıltıcı bulundu (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 16; hukuki tavsiye değildir)
- Üst üste yığılmış birden çok garanti: bilinçli müşterinin gözünde teklifi ucuzlatır
- Hukuk diliyle dolu garantiler: müşteri göz gezdirir ve en kötüsünü varsayar

Garanti metninin Türkçe yazımı için `pazarlama:metin-yazarligi`.

---

## Sık yapılan hatalar

### Teslim edebileceğinden fazlasını vaat etmek

"Cironu ikiye katlamazsak paran iade, üstüne belirli bir tutar." 50 müşteriden biri bile başarısız olup ek tutarlı iadeyi alır ve Şikayetvar'a ya da sosyal medyaya yazarsa teklif kalıcı olarak zarar görür.

Stres testi: Müşterilerin %10'u garantiyi kullanırsa ne olur?

### Çok fazla koşulu olan koşullu garantiler

"24 modülün hepsini izlediysen, 6 ödevin hepsini yaptıysan, her canlı derse katıldıysan ve toplulukta haftada en az bir kez paylaşım yaptıysan iade."

Müşteri bunu "iade almayı imkânsız hâle getirmişler" diye okur. Güven düşer.

En fazla iki koşul. Birbiriyle yakından ilgiliyse üç ("kursu bitirdin VE son projeyi teslim ettin VE bize bir soru gönderdin").

### Garantiyi ince yazıya gömmek

Garanti en güçlü inanç kaldıracınsa onu satış sayfasında büyük puntoyla göster. Satın al düğmesinin üstüne taşı.

### Garantiyi gözden geçirmeyi unutmak

Garanti metnini altı ayda bir yeniden oku. Bir yıl önce işe yarayan ifade, teklifte sonradan yaptığın bir değişiklikle anlamını yitirmiş olabilir.

### Garantiyi kanıtın yerine koymak

Güçlü kanıt + zayıf garanti > güçlü garanti + zayıf kanıt. Sıra önemlidir. Önce kanıtı kur, sonra garantiyi üstüne ekle.

---

## Garantisiz durmanın dürüst gerekçesi

Garantisiz duruş ("iade yok, bu kesin") şu durumlarda işe yarar:

- Müşterinin bilinç düzeyi yüksek
- Satıştan önce başvuru veya seçim süreci var
- Fiyat premium veya lüks bandında
- Marka yerleşik
- Kanıt ezici
- Ve Türkiye'de: satış yasal cayma istisnalarından birine giriyor ya da müşteri işletme

Söylediğin şey şu: "Garantiye ihtiyacımız yok, çünkü iş gerçek, müşteri kendini seçti ve iade pazarlığına girmeyeceğiz."

Yanlış kitle bunu soğuk ya da şüpheli okur. Doğru kitle özgüven olarak okur. Müşterini tanı.

---

## Teşhis

Garantisi olmayan (veya zayıf olan) bir teklifi denetlerken sor:

1. **Müşterinin gerçek riski ne?** Somutlaştır. ("Bu kadar para veriyorum ve belki hiç yeni müşteri kazanamayacağım.")
2. **Bu riski hangi garanti yapısı tersine çevirir?** Sekiz türden biriyle eşleştir.
3. **Yasal zemin ne?** Yasanın zaten verdiğini garanti diye sunuyor musun? "İade yok" diyorsan bu satış yasal istisnaya giriyor mu?
4. **Dürüst iade toleransın ne?** İade oranı × iade maliyeti hesapla; kaldırabilir misin?
5. **Garanti müşterinin bilinç düzeyine uyuyor mu?** Premium müşteri garantisiz duruşu, ilk kez alan müşteri koşulsuz iadeyi ister.

Tekliflerin çoğunun garantisi yanlış değildir, *hiç* garantisi yoktur. Herhangi bir garanti eklemek neredeyse her zaman artış getirir. Doğrusunu eklemek ise asıl kaldıraçtır.
