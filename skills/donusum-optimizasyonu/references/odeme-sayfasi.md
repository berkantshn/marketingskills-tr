# Türk E-Ticaretinde Sepet ve Ödeme Sayfası

Kendi sitesinden satış yapan bir e-ticaret işletmesinde sepetten siparişe kadar olan yol: sepet, teslimat bilgileri, ödeme yöntemi, (kartla ödemede) bankanın 3D Secure doğrulaması ve sipariş onayı. Bu dosya her adımda Türk alışverişçinin beklentilerini ve dönüşümü düşüren sık hataları anlatır.

Hitabı `.agents/urun-pazarlama.md` dosyasındaki **Marka sesi** → **Hitap** alanından al. Aşağıdaki örnek metinler "sen" hitabıyla yazıldı; "siz" kullanan markada aynı yapıyı koru, yalnız fiilleri ve iyelik eklerini değiştir.

Mevzuatla ilgili her nokta kısa bir özettir; kaynak ve ayrıntı `pazarlama:pazarlama-mevzuati` referanslarındadır. Bu dosyada `references/...` diye anılan mevzuat dosyaları (`kvkk.md`, `iys-ticari-ileti.md`, `tuketici-ve-abonelik.md`, `reklam-ve-etkileyici.md`, `indirim-ve-fiyat.md`, `pazaryeri-ve-vergi.md`, `teyit-gerekenler.md`) o skill'e aittir. Bu bilgiler hukuki tavsiye değildir.

Örneklerdeki TL tutarları yalnız yazım biçimini gösterir (binlik ayırıcı nokta, kuruş ayırıcı virgül, tutardan sonra "TL"); fiyat önerisi değildir.

## Contents
- Akışın genel düzeni
- Sepet ve ücretsiz kargo eşiği
- Ödeme seçenekleri (kart ve taksit, 3D Secure, havale/EFT, kapıda ödeme)
- Teslimat ve fatura bilgileri formu
- Güven işaretleri
- Ön bilgilendirme, sözleşme ve onay kutuları
- Mobilde ödeme
- Ödeme sayfası ölçümü

---

## Akışın genel düzeni

- **Misafir alışveriş varsayılan olsun.** Üyelik, siparişten sonra tek adımla önerilir ("Bilgilerini kaydedelim mi? Yalnız şifre belirle"). Ödemeden önce zorunlu üyelik, sepet terkinin bilinen nedenlerinden biridir. Kayıt akışı için `pazarlama:kayit-akisi`.
- **Tek sayfa mı, adım adım mı:** İkisi de çalışabilir; önemli olan kullanıcının nerede olduğunu ve kaç adım kaldığını bilmesi. Adım adım akışta adımları adlandır ("Teslimat", "Ödeme", "Onay") ve geri dönünce girilen bilgiler kaybolmasın.
- **Sipariş özeti her adımda görünür olsun:** ürünler, ara toplam, kargo, varsa kapıda ödeme bedeli ve indirim, KDV dâhil genel toplam. Mobilde özet daraltılabilir ama genel toplam hep görünür kalmalı.
- **Sürpriz yok:** Genel toplam, kullanıcının sepette gördüğü tutardan ödeme adımında habersizce yükselmemeli.
- **Siteden çıkaran öğeleri azalt:** Ödeme adımlarında üst menüyü, kampanya bantlarını ve "ilginizi çekebilir" ürünlerini sadeleştir.

## Sepet ve ücretsiz kargo eşiği

### Ücretsiz kargo eşiği
"Belirli tutarın üzerinde kargo bedava" Türk e-ticaretinde yaygın bir beklentidir ve sepet tutarını yükseltmek için güçlü bir araçtır.

- **Eşiği nasıl seçersin:** Sık kullanılan yaklaşım, eşiği ortalama sepet tutarının biraz üstüne koymaktır; böylece birçok müşteri bir ürün daha eklemeye değer bulur. Eşiği kargo maliyetin ve ürün marjınla birlikte hesapla, sonra test et. Marj ve fiyat kararı için `pazarlama:fiyatlandirma`, kampanya kurgusu için `pazarlama:teklif-tasarimi`.
- **İlerleme çubuğu:** Sepette ve mini sepette kalan tutarı göster. Değişkene ek getirmeyen bir cümle kur:
  - İyi: "Ücretsiz kargoya kalan tutar: 85,00 TL"
  - Kaçın: "{tutar}'lik daha ürün ekle" (tutara göre ek değişir, "85 TL'lik" ile "100 TL'lik" farklı okunur)
- **Eşiğe yakın öneri:** Kalan tutara uygun, düşük fiyatlı tamamlayıcı ürünler öner (çorap, şarj kablosu, yedek filtre).
- **Koşul ana mesajda:** "Ücretsiz kargo" bir sepet tutarına bağlıysa koşulu aynı cümlede yaz ("750 TL ve üzeri siparişlerde kargo ücretsiz"). Koşullu "ücretsiz" ifadesinin nasıl gösterileceği: `pazarlama:pazarlama-mevzuati` (bkz. `references/reklam-ve-etkileyici.md`).

### Kargo ücreti ve teslim süresi
- Kargo ücretini ürün sayfasında ve sepette göster; ödeme adımında ilk kez görünmesin. Tüketicinin ödeyeceği teslim giderleri bildirilmelidir (`references/reklam-ve-etkileyici.md`).
- Tahmini teslim bilgisi ver ("Yarın kargoda", "Pazartesi kapında"). Verdiğin süreyi tutabildiğinden emin ol: satıcı, siparişi taahhüt ettiği süre içinde yerine getirmekle yükümlüdür (`references/tuketici-ve-abonelik.md`).
- Kargo firmasının adını yazmak (Yurtiçi, Aras, MNG/DHL eCommerce, Sürat, PTT, HepsiJet, Trendyol Express gibi) belirsizliği azaltır; teslimat noktası veya kargo şubesinden teslim alma seçeneğin varsa göster.

### Kupon alanı
Büyük ve boş bir "İndirim kodu" kutusu, kodu olmayan kullanıcıyı siteden çıkıp kod aramaya gönderebilir. Kupon alanını bir bağlantının arkasına daralt ("İndirim kodun var mı?"). Kupon uygulandığında indirimin nereden düştüğünü özetle göster.

## Ödeme seçenekleri

Seçenekleri kullanım sıklığına göre sırala; en çok kullanılan en üstte ve önceden açık olsun. Gereksiz seçenek kalabalığından kaçın: hiç kullanılmayan bir yöntemi listeden çıkarmak seçimi kolaylaştırır. Kabul edilen ödeme araçları en geç sipariş öncesinde belirtilir (`references/tuketici-ve-abonelik.md`).

### Kredi kartı ve taksit

Türk alışverişçi, özellikle yüksek tutarlı alışverişte, ödeme yapmadan önce taksit seçeneklerini görmek ister.

**Taksit tablosu:**
- Ürün sayfasında "Taksit seçenekleri" sekmesi veya açılır tablosu; sepette de kısa bir özet ("Peşin fiyatına 3 taksit" gibi, yalnız gerçekten vade farkı yoksa).
- Ödeme adımında kart numarasının ilk haneleri yazılınca o kartın taksit seçeneklerini otomatik göster.
- Her satırda: taksit sayısı, aylık tutar ve **toplam tutar**. Vade farkı varsa toplam tutarın peşin fiyattan farkı açıkça görünsün.
- Kart programlarına göre (Bonus, World, Maximum, Axess gibi) farklı seçenek sunuyorsan tabloyu kart ailesine göre sekmele.
- Taksit tutarını öne çıkaran her yerde toplam fiyat ve taksit sayısı da okunur büyüklükte gösterilir: `pazarlama:pazarlama-mevzuati` (bkz. `references/reklam-ve-etkileyici.md`). Hukuki tavsiye değildir.

**Tabloyu elle yazma.** Bazı ürün gruplarında kartla taksit sayısı sınırlı olabilir veya taksit hiç uygulanmayabilir; banka ve ödeme altyapısının kampanyaları da sık değişir. Altyapın (iyzico, PayTR, Param gibi) taksit sorgusu sunuyorsa tabloyu oradan üret; sunmuyorsa ürün grubun için güncel taksit sınırını altyapından ve bankandan teyit et.

**Kart formu:**
- Kart numarası, son kullanma tarihi ve güvenlik kodu alanlarında otomatik doldurmayı açık bırak: `autocomplete="cc-number"`, `cc-exp`, `cc-csc`, `cc-name`. Bu değerlerin tanımı: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/autocomplete (İngilizce). Tarayıcı, kayıtlı kart bilgisini kullanıcı doğrulamasından sonra doldurabilir; otomatik doldurmayı kapatmak, buna alışmış kullanıcıyı cezalandırır.
- Kart numarasında sayı klavyesi aç (`inputmode="numeric"`; https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inputmode (İngilizce)) ve numarayı dörtlü gruplar halinde biçimlendir.
- Kart sahibinin adı tek alan olsun.
- Kartın türünü (Visa, Mastercard, Troy) numaradan otomatik tanı; ayrıca seçtirme.
- Kart bilgisini kendi sunucunda saklama; tekrar alışverişte tek tıkla ödeme için altyapının kart saklama ürününü kullan.

### 3D Secure doğrulaması

Türkiye'de kartlı ödemede 3D Secure (bankanın SMS ile gönderdiği şifreyle doğrulama) yaygındır. Doğrulama sayfası bankaya aittir; senin kontrolünde olan, öncesi ve sonrasıdır:

- Kullanıcıyı bankaya göndermeden önce ne olacağını söyle ("Bankandan gelecek SMS şifresiyle ödemeyi onaylayacaksın").
- Bankadan dönüşte sepet, adres ve seçilen taksit kaybolmasın; başarısız ödemede form dolu kalsın.
- Banka hata kodlarını anlaşılır Türkçeye çevir ve çözüm öner:
  - "Kartın internet alışverişine kapalı olabilir. Bankanın mobil uygulamasından açıp tekrar deneyebilirsin."
  - "Kart limitin bu tutar için yeterli görünmüyor. Başka bir kartla veya havale/EFT ile ödeyebilirsin."
  - "SMS şifresi zamanında girilmedi. Tekrar denemek için aşağıdaki düğmeye bas."
- Başarısız ödemede tek tıkla tekrar deneme, başka kart ve başka ödeme yöntemi seçeneklerini aynı ekranda sun.
- Mobilde kullanıcı SMS'i okumak için mesaj uygulamasına geçer; geri döndüğünde sayfanın yenilenmediğinden ve zaman aşımına düşmediğinden emin ol.

### Havale/EFT

Yüksek tutarlı alışverişte, kurumsal alıcılarda ve kartını internette kullanmak istemeyen müşterilerde hâlâ tercih edilir.

- Banka adı, IBAN ve alıcı ünvanını "Kopyala" düğmeleriyle göster; IBAN'ı dörtlü gruplar halinde yaz.
- Açıklamaya yazılacak sipariş numarasını öne çıkar ("Açıklama alanına yalnız sipariş numaranı yaz: 104582").
- Ödemenin ne kadar süre içinde beklendiğini ve süre geçerse siparişe ne olacağını yaz; hatırlatmayı sipariş e-postasında ve SMS'te tekrarla (sipariş bildirimi olarak, içine kampanya koymadan: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`).
- Ödemeyi elle eşleştirmek gecikmeye yol açar; bankanın veya altyapının sunduğu otomatik eşleştirme seçeneklerini araştır.
- **Havale indirimi:** "Havale/EFT ile ödemede ek indirim" kararı ödeme yöntemleri arasındaki maliyet farkına dayanır. Net gelire etkisini `pazarlama:fiyatlandirma` ile hesapla. İndirimin nasıl gösterileceği (önceki fiyat, KDV dâhil tutar) için `references/indirim-ve-fiyat.md`'ye bak; havale indiriminin indirim ilanı kurallarıyla ilişkisini hukukçuna teyit ettir.

### Kapıda ödeme

Yeni ve tanınmayan bir sitede alışveriş yapan, kart bilgisini paylaşmak istemeyen veya kartı olmayan müşteri için güven verir.

- Kapıda nakit mi, kapıda kartla ödeme mi, ikisi mi sunulduğunu yaz.
- Kapıda ödeme için ek hizmet bedeli alıyorsan bedeli seçeneğin hemen yanında ve sipariş özetinde, kullanıcı siparişi onaylamadan önce göster. Teslim giderleri ve kabul edilen ödeme araçları sipariş öncesinde bildirilmelidir (`references/tuketici-ve-abonelik.md`, `references/reklam-ve-etkileyici.md`).
- Teslim alınmayan siparişler gidiş ve dönüş kargosu demektir. Riski azaltmak için:
  - Kapıda ödemeli siparişi kısa bir arama veya SMS ile teyit et (siparişle ilgili bilgilendirme iletisi olarak, içine kampanya koymadan: `references/iys-ticari-ileti.md`)
  - Kapıda ödemeyi tutar, ürün grubu veya müşteri geçmişine göre sınırla
  - Teslim alınmama oranını müşteri ve bölge bazında izle
- Kapıda ödeme hizmetinin koşullarını ve bedelini kargo firmasıyla teyit et.

### Diğer seçenekler
Dijital cüzdan ve alışveriş kredisi gibi seçenekleri ancak ödeme altyapın destekliyorsa ve kitlen gerçekten kullanıyorsa ekle. Pazaryerine alışmış kullanıcı için tanıdık bir ödeme yöntemi, yeni bir seçenekten daha çok güven verir.

## Teslimat ve fatura bilgileri formu

Genel form ilkeleri için [formlar.md](formlar.md). Ödeme sayfasına özgü noktalar:

### Adres
- Alan sırası: ad soyad, telefon, il, ilçe, mahalle, adres satırı (cadde/sokak, bina ve daire no), isteğe bağlı adres başlığı ("Ev", "İş").
- İl ve ilçeyi açılır listeden seç; ilçe listesi seçilen ile göre dolsun, mahalle listesi ilçeye göre. Listelerde Türkçe karaktersiz yazımla da arama yapılabilsin ("Eskisehir" → "Eskişehir").
- Otomatik doldurma değerleri: il için `address-level1` (adresin birinci idari düzeyi; MDN tanımına göre genellikle il veya eyalet), ilçe için `address-level2` (ikinci idari düzey), adres satırı için `street-address`, posta kodu için `postal-code`. Kaynak: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/autocomplete (İngilizce).
- Posta kodunu kargo firman gerçekten istemiyorsa zorunlu yapma.
- Telefonda `+90` önceden seçili, `0532...`, `532...` veya boşluklu yazım kabul edilip senin tarafında düzeltilsin (ayrıntı: `pazarlama:kayit-akisi`).
- "Fatura adresim teslimat adresimle aynı" seçeneği varsayılan olarak işaretli olabilir; fatura adresi ayrıysa alanlar ancak işaret kaldırılınca açılsın.
- Üye müşteride kayıtlı adresleri kart görünümünde listele, yeni adres eklemeyi tek dokunuşa indir.

### Fatura
- "Bireysel" ve "Kurumsal" seçimi. Kurumsal alanları (firma ünvanı, vergi dairesi, vergi numarası) yalnız "Kurumsal" seçilince göster.
- T.C. kimlik numarasını yalnız gerçekten gerekiyorsa ve nedenini yazarak iste ("Faturan için gerekli"); ne zaman zorunlu olduğunu ve e-Arşiv / e-Fatura ayrımını mali müşavirine sor. Kişisel veriyi amaçla sınırlı tutma ilkesi için `pazarlama:pazarlama-mevzuati` (bkz. `references/kvkk.md`), e-Fatura ve e-Arşiv eşikleri için `references/pazaryeri-ve-vergi.md` bölüm 8. Hukuki tavsiye değildir.
- Vergi numarası alanında sayı klavyesi aç ve hane sayısını yazarken denetle.

## Güven işaretleri

Logolarla dolu bir alt bilgi (footer), gerçek ve doğrulanabilir bilgilerin yerini tutmaz. Ödeme sayfasının yakınında ve sitenin alt bilgisinde:

- **İletişim bilgileri:** Ticaret unvanı, adres, telefon, e-posta ve (varsa) WhatsApp destek hattıyla çalışma saatleri. Kendi sitesinden satış yapan satıcının bu bilgilerden bazılarını ana sayfadan doğrudan ulaşılan bir "İletişim" alanında göstermesi gerekir; liste için `pazarlama:pazarlama-mevzuati` (bkz. `references/pazaryeri-ve-vergi.md`).
- **İade ve değişim:** Kısa ve sade bir özet ("Beden olmadıysa değiştir, iade kodunu hesabından al") ve tam koşullara bağlantı. İade süresini ve iade kargosunun kimden olduğunu yazarken mevzuattan aktar, kendin uydurma: `references/tuketici-ve-abonelik.md`. Cayma hakkını "bize özel iade garantisi" gibi sunma (`references/reklam-ve-etkileyici.md`). Mevzuatın üstünde bir iade kolaylığı sunuyorsan bunu ayrı ve açık yaz.
- **Güvenli ödeme:** Ödeme altyapısının logosu, 3D Secure ve kart bilgisinin senin sunucunda tutulmadığı bilgisi (doğruysa). Doğrulayamadığın teknik iddiaları ("%100 güvenli", belirli bir şifreleme düzeyi) yazma.
- **Yorumlar ve puan:** Yalnız satın alanların yorumları; olumsuzlar da görünür (`references/reklam-ve-etkileyici.md`). Pazaryeri mağaza puanını veya Google Yorumları puanını gösteriyorsan güncel değeri ve kaynağını yaz.
- **ETBİS:** Kendi sitesinde veya uygulamasında satış yapanlar faaliyete başlamadan önce e-Devlet üzerinden ücretsiz kaydolur; yalnız yurt içi pazaryerlerinde veya yalnız sosyal medyada satanların kayıt yükümlülüğü yok. Ceza tutarı resmî kaynaklarda çelişiyor (`references/pazaryeri-ve-vergi.md` bölüm 7, `references/teyit-gerekenler.md`; resmî portal: https://etbis.ticaret.gov.tr). Portaldaki duyuruya göre ETBİS karekod uygulaması sonlandırılmış; eski karekod rozetini güven işareti diye önerme.
- **Kargo ve teslim:** Kargo firması, tahmini teslim süresi, sipariş takibi bağlantısı.
- **Fiziksel varlık:** Mağaza, showroom veya üretim yeri varsa adresi ve fotoğrafı; Google İşletme Profili bağlantısı.

## Ön bilgilendirme, sözleşme ve onay kutuları

**Kural özeti:** Tüketici ödeme yükümlülüğüne girmeden önce temel bilgiler bir arada gösterilmeli ve tüketicinin ön bilgileri edindiğini teyit etmesi sağlanmalıdır. Bu adım kaldırılamaz; yalnız sadeleştirilebilir. Pazaryerinde bu yükümlülük satıcı ve pazaryeri arasında paylaşılır. Ayrıntı: `pazarlama:pazarlama-mevzuati` (bkz. `references/tuketici-ve-abonelik.md`, pazaryeri için `references/pazaryeri-ve-vergi.md`). Hukuki tavsiye değildir.

**Sadeleştirme yolları:**
- Ön bilgilendirme formunu ve mesafeli satış sözleşmesini siparişin bilgileriyle (ürünler, toplam tutar, teslimat adresi, satıcı bilgileri) otomatik doldur; kullanıcı kendi siparişini okusun.
- Metni ayrı bir sayfaya göndermek yerine sipariş özetinin hemen altında kaydırılabilir bir kutuda veya açılır pencerede göster; kullanıcı ödeme adımından çıkmasın.
- Onay kutusu ile "Siparişi onayla" düğmesini yan yana tut; kutu işaretlenmemişse hata metni kutunun yanında çıksın ve kullanıcının girdiği bilgiler silinmesin.
- Düğme metni ödeme yükümlülüğünü anlatsın ("Siparişi onayla ve öde"); "Devam" gibi belirsiz bir metin kullanma.

**Örnek düzen ("sen" hitabıyla):**

```
Genel toplam (KDV dâhil): 1.249,90 TL

[ ] Ön Bilgilendirme Formu'nu ve Mesafeli Satış Sözleşmesi'ni okudum, onaylıyorum.

Kampanya ve yeniliklerden haberdar olmak istersen (isteğe bağlı, istediğin zaman vazgeçebilirsin):
[ ] E-posta ile
[ ] SMS ile

Kişisel verilerinin nasıl işlendiğini Aydınlatma Metni'nde bulabilirsin.

[Siparişi onayla ve öde]
```

- **Ticari ileti onayı** kendi kutusudur: önceden işaretli olamaz ve satın alma bu onaya bağlanamaz (`references/iys-ticari-ileti.md`). İYS onayları kanal bazında (arama, mesaj, e-posta) tuttuğu için kanalları ayrı kutularla almak kaydı netleştirir. Kurum da farklı amaçlar (ör. sipariş bildirimi ve kampanya) için tek onay yerine ayrı seçim istiyor (`references/kvkk.md` bölüm 3).
- **KVKK aydınlatması** ayrı bir bağlantıdır; açık rıza gerekiyorsa ayrı ve boş bir kutuyla alınır, aydınlatmayla tek kutuda birleştirilmez (`references/kvkk.md`).
- Onay kutularının ve düğmenin tam metnini, işletmene göre hukukçuna kontrol ettir.

Bu adımlar deney konusu değildir: onay kutusunu kaldırmak, önceden işaretlemek veya sözleşmeyi gizlemek dönüşüm testi olarak önerilmez. Test edilebilecek olan sunuluş biçimidir (kutunun yeri, metnin açılma şekli).

## Mobilde ödeme

- Tek sütun düzen; ekranın altına sabitlenmiş "Siparişi tamamla" düğmesi ve yanında genel toplam.
- Alan türüne uygun klavye: telefon için `type="tel"`, kart ve vergi numarası için `inputmode="numeric"`, e-posta için `type="email"`.
- Otomatik doldurmayı açık bırak (ad, telefon, adres, kart).
- İl, ilçe ve mahalle listeleri dokunmatik ekranda aranabilir olsun.
- Sipariş özeti daraltılabilir, genel toplam her an görünür.
- 3D Secure için SMS uygulamasına geçişte oturum ve sepet korunur.
- Gerçek cihazlarda dene: orta ve alt segment Android telefonlarda ve mobil veriyle.
- Instagram veya TikTok uygulama içi tarayıcısında ödeme akışının sonuna kadar çalıştığını kontrol et.

## Ödeme sayfası ölçümü

### Huni adımları
1. Sepet görüntüleme
2. Ödemeye başlama
3. Teslimat bilgilerini tamamlama
4. Ödeme yöntemi seçimi (kart, havale/EFT, kapıda ödeme)
5. Taksit seçimi (kartla ödemede)
6. 3D Secure'a gönderme ve dönüş
7. Ödeme sonucu (başarılı / başarısız, banka hata koduyla)

### İzlenecek oranlar
- Adımlar arası terk, cihaza ve trafik kaynağına göre
- Ödeme yöntemine göre tamamlanma
- 3D Secure başarısızlık oranı ve en sık banka hata kodları
- Seçilen taksit sayısının dağılımı
- Ücretsiz kargo eşiğine yaklaşan sepetlerin eşiği geçme oranı
- Havale/EFT siparişlerinde ödemenin gelme oranı
- Kapıda ödemeli siparişlerde teslim alınmama oranı

### Satın almayı doğru saymak
- Kartla ödemede satın almayı, ödeme altyapısının ödeme sonucunu sunucuna bildirmesiyle say (bu bildirimin adı altyapıya göre değişir: bildirim adresi, callback, webhook). "Teşekkürler" sayfasının görüntülenmesi tek başına güvenilir değildir: sayfa yenilenebilir, 3D dönüşünde hata olabilir, aynı sipariş iki kez sayılabilir.
- Havale/EFT ve kapıda ödemede "sipariş" ile "ödeme" ayrı olaylardır. Sipariş anını dönüşüm say, ödeme ve teslim sonucunu ayrıca izle; aksi halde bu yöntemlerin dönüşüm oranı gerçekte olduğundan yüksek görünür.
- Tarayıcı tarafı ve sunucu tarafı ölçüm birlikte kullanılıyorsa aynı siparişin iki kez sayılmasını önle.
- Çerez onayı vermeyen ziyaretçiler tarayıcı tarafı ölçümde görünmeyebilir; adımlar arası oranlar bu yüzden kayabilir. Onay ve ölçüm ilişkisi: `pazarlama:pazarlama-mevzuati` (bkz. `references/kvkk.md`). Hukuki tavsiye değildir.

Kurulum ayrıntısı için `pazarlama:donusum-takibi` ve `pazarlama:analitik`. Terk edilen sepet hatırlatmaları için `pazarlama:eposta-akislari` ve `pazarlama:sms-ve-whatsapp`; sepet hatırlatmasının türü hâlâ resmî olarak açıklanmadı; henüz satın alma olmadığı ve amacı satışı tamamlatmak olduğu için tanıtım niteliği ağır basar (`references/iys-ticari-ileti.md` bölüm 5, `references/teyit-gerekenler.md`), yalnız onayı olan alıcıya gönder.
