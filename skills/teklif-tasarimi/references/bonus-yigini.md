# Bonus Yığını

Ana teklifi değersizleştirmeden algılanan değeri artıran bonuslar nasıl eklenir. E-ticarette bonusun karşılığı çoğu zaman "hediye"dir (hediye ürün, numune, hediye paketi); ilkeler aynıdır.

## Bonuslar aslında ne yapar

Aynı anda üç iş görür:

1. Teklifin toplam **algılanan değerini artırır**
2. **Algılanan riski azaltır**: ana ürün beklentiyi karşılamasa bile "en azından X'i bedavaya aldım"
3. **Belirli satın alma itirazlarını kapatır**: her bonus tek bir itirazı hedefleyebilir

Hafife alınan üçüncüsüdür. Zayıf bonus yığınları müşteriye dört genel "ekstra" atar. Güçlü bonus yığınları müşterinin belirli tereddütlerini okur ve onları sırayla kapatır.

---

## Temel ilke: itiraz kapatan bonuslar

Müşterinin her büyük itirazı için onu kapatan bir bonus ekle.

### Sık itirazlar → eşleşen bonus

| İtiraz | Hedefli bonus |
|---|---|
| "Bunu uygulamaya vaktim yok" | İlk hafta senin yerine kurulum |
| "Hangi araçları kullanacağımı bilmiyorum" | Denenmiş araç listesi ve indirim kodları |
| "Ya takılırsam?" | 30 gün yazılı destek (Slack, Discord veya WhatsApp grubu) |
| "Ekibimi ikna edebileceğimden emin değilim" | Ekibe sunulacak hazır sunum |
| "Benzerini denedim, işe yaramadı" | Tam olarak senin durumundaki birinin vakası |
| "Benim sektörümdeki özel durum ne olacak?" | Sektöre özel ek rehber |
| "Bir sürü yeni araç mı öğreneceğim?" | Önerdiğimiz araçlar için hazır şablonlar |
| "Ya bitiremezsem?" | 30. günde birebir takip görüşmesi |
| "Benim durumum ortalama müşteriden karmaşık" | Planı uyarlamak için birebir başlangıç görüşmesi |
| "Ürün bana uyar mı?" (e-ticaret) | Numune veya deneme boyu, beden/cilt tipi danışmanlığı |
| "Hediye olarak alıyorum, nasıl verilecek?" (e-ticaret) | Hediye paketi ve not kartı |

Dört ayrı itirazı kapatan dört bonus, dört genel "ekstra"dan çok daha iyi dönüştürür.

### Müşterinin gerçek itirazlarını nasıl bulursun

1. Son 6 ayın iade taleplerini, müşteri hizmetleri yazışmalarını ve satış görüşmesi notlarını oku. E-ticarette ürün yorumlarını, pazaryeri soru-cevaplarını ve Şikayetvar kayıtlarını da tara.
2. Kendi satış sayfanı yüksek sesle oku, aklına gelen her şüpheyi yaz.
3. Yakın zamanda alan 3 müşteriye sor: "Neredeyse almaktan vazgeçirecek şey neydi?"

Cevaplar 3-6 itiraz etrafında toplanır. Her biri için bir bonus kur. Müşteri araştırması yöntemi için `pazarlama:musteri-arastirmasi` (henüz yayımlanmadıysa orijinal paketteki `customer-research`).

---

## Bonus değerinin hesabı

Her bonusun belirtilen bir değeri vardır (ayrıca satın alınsa ne tutacağı). Bonuslar:

1. **Müşterinin doğrulayabileceği bir değere sahip olmalı.** Benzer bir ürün veya hizmetle karşılaştır. "Tek başına satılan şablon paketimizin fiyatı" demek, dayanaksız büyük bir "değerinde" rakamından iyidir. (Tek başına mı? Neye göre?)

2. **Toplamda ana teklif fiyatının 2 katından az olmalı.** Ana ürünün yaklaşık 1,5 katı değerinde bonus rahat durur. Ana ürünün yirmi katı "bonus değeri" dolandırıcılık gibi okunur.

3. **İstesen ayrıca satabileceğin şeyler olmalı.** Bir bonusu asla tek başına satmayacaksan belirttiğin değer gerçek değildir. Bilinçli müşteri bunu anlar.

4. **Her birinin somut, adı konmuş bir sonucu olmalı.** "Bonus: pazarlama araç kutusu" zayıftır. "Bonus: ilk 90 gün için 12 hazır Notion şablonu; değeri, aynı paketin sitemizde tek başına satıldığı fiyattır" güçlüdür.

**Türkiye notu:** Reklamdaki değer ve fiyat iddiaları doğru ve kanıtlanabilir olmalıdır; satın almaya bağlı hediyede hediyenin miktarı ve geçerlilik süresi açıklanır ve verilen hediye taahhüt edilenden farklı olamaz. "Değeri … TL" yazıyorsan bu rakamın dayanağını (ürünün gerçekten o fiyata satıldığı yer) saklayabilmelisin. Bkz. `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` ve `references/cekilis-ve-kampanya.md`. Bu bilgiler hukuki tavsiye değildir.

---

## İşe yarayan 4 bonus kalıbı

Güçlü tekliflerin çoğu tam olarak 3-5 bonus yığar. Fazlası dolgu gibi hissettirir; azı bazı itirazları açık bırakır.

Sık kullanılan bir yapı:

| # | Tür | Amacı | Tipik içerik |
|---|---|---|---|
| 1 | **Hız bonusu** | Bekleme süresi itirazını kaldırır | Şablonlar, örnek dosyalar, hızlandırıcılar |
| 2 | **Güven bonusu** | Başarısızlık itirazını kaldırır | Vaka çalışması, yöntem dokümanı, örnek kitaplığı |
| 3 | **Takılma bonusu** | "Ya takılırsam" itirazını kaldırır | Ofis saatleri, yazılı destek, istendiğinde yardım |
| 4 | **Karar bonusu** | "X ile Y arasında seçim yapmam gerekiyor" itirazını kaldırır | İndirim kodlu araç listesi, denenmiş öneriler |
| 5 (isteğe bağlı) | **Beklenenden büyük bonus** | Hayal edilen sonucu genişletir | Yan teslimat, ilgili bir çerçeve, ortak teklifi |

B2B metin yazarlığı kursu için örnek (fiyatlar ana kurs fiyatına göre oranlanmıştır):

| # | Bonus | Kapattığı itiraz |
|---|---|---|
| 1 | "30 kazanan satış sayfası şablonu (son güncelleme: bu çeyrek)": tek başına satıldığı fiyat, kurs fiyatının yaklaşık %15'i | "Sıfırdan yazmaya vaktim yok" |
| 2 | "Bu çerçeveleri kullanan ajanslardan 9 vaka": değer belirtilmez (satılan bir varlık değil, kanıt) | "Bu benim durumumda gerçekten işe yarar mı?" |
| 3 | "60 gün yazılı destek ve haftalık ofis saatleri": kursun yaklaşık %25'i | "Belirli bir projede takılırsam ne olacak?" |
| 4 | "Araç listesi: kullandığımız 5 araç ve indirim kodları": yıllık tasarruf tutarı, araçların kendi fiyatlarından hesaplanır | "Neyi kullanacağımı bilmiyorum" |
| 5 | "Ek oturum: proje başına daha yüksek ücret nasıl istenir": kursun yaklaşık %15'i | Fiyat koyma özgüveni (komşu bir hayal edilen sonuç) |

Toplam belirtilen değer, ana kurs fiyatının 2 katının altında kalmalı. Her bonus gerçek bir itirazı kapatıyor.

---

## Bonuslar ne zaman geri teper

### Şişirilmiş değerler

Düşük tutarlı bir ürünün üstüne "bugüne özel, katlarca değerinde bonus" yazmak. Bu orantısızlık ele verir; her bilinçli müşterinin saçmalık alarmı çalar.

Belirtilen değerler savunulabilir olmalı. Karşılaştırılabilir bir fiyat gösteremiyorsan değeri yazma.

### Ana teklifi değersizleştiren bonuslar

Ana teklifin "satış sayfanı yazarım" ise ve bonusun "üstelik ömür boyu ücretsiz düzeltme!" ise, bonus ana teslimatın eksik olduğunu ima eder. Müşteri bu kez bonussuz neden alsın diye düşünür.

Bonuslar eksik bir ana ürünün yamaları değil, tamamlanmış bir ana ürüne *ek* olmalıdır.

### Ana ürünün yerine geçen bonus yığını

Etrafı harika bonuslarla çevrili zayıf bir ana ürün, satış anında dönüştürür ama öfkeli iade talepleri üretir. Müşteri bonusları satın aldı, ana ürünü aldı, kandırılmış hissetti.

Sıra: *önce* güçlü ana ürün, sonra belirli itirazları kapatan bonuslar.

### Fazla yüksek yığın

Yüksek değerli 5'ten fazla bonus "kurs hocası satış hunisi" gibi okunmaya başlar. Premium müşteri bonus listesini tamamen görmezden gelir, orta segment müşteri kendisine ek satış yapıldığını hisseder, yeni müşterinin kafası karışır.

Her birinin belirli bir amacı olan 3-5 bonus. Sınırı koru.

### Herkesle aynı bonuslar

Kategorindeki her kursta "BONUS! Özel topluluk erişimi!" varsa bu bonus değil, masaya oturma bedelidir. E-ticarette de "hediye numune" herkesin verdiği bir şeyse ayırt edici değildir. Her rakip aynı bonusları veriyorsa hiçbiri fark yaratmaz.

Müşterinin durumuna özgü bonuslar bul. SaaS odaklı bir müşteri için SaaS'a özel bir bonus, genel bir "özel topluluk"u her zaman yener.

---

## Bonus teslimi: zamanlama önemlidir

İlk gün verilen bonus "ya hiç kullanmazsam?" riskini kapatır.
4. haftada verilen bonus ivmeyi korur.
Bitirişte verilen bonus bitirmeyi ödüllendirir.

Zamanlamayı bilerek karıştır:

- İlk gün: hız bonusları (şablonlar, örnek dosyalar, araç seti)
- 2-4. hafta: destek bonusları (yazılı destek, ofis saatleri, takip görüşmeleri)
- Bitiriş: kimlik bonusları (sertifika, mezun topluluğu)

Bütün bonusları baştan alan müşteri bırakmaya daha yatkındır (istediğini aldı, bitirme isteği kalmadı). Bazı bonusları bitirişte alan müşteri bitirmeye (ve tavsiye etmeye) daha yatkındır.

E-ticarette karşılığı: hediye ürünü siparişle göndermek ilk izlenimi güçlendirir; "ikinci siparişte geçerli" hediye çeki ise tekrar alımı tetikler. Hediye çekinin geçerlilik süresini ve şartlarını açıkça yaz (`pazarlama:pazarlama-mevzuati` → `references/cekilis-ve-kampanya.md`; hukuki tavsiye değildir).

---

## Denetim

Mevcut bir teklifteki her bonus için sor:

1. **Hangi satın alma itirazını kapatıyor?** Bir tane bile sayamıyorsan dolgudur.
2. **Savunulabilir belirtilen değeri ne?** Karşılaştırılabilir bir fiyat gösteremiyorsan TL tutarını kaldır.
3. **Müşteri onu ilk gün mü, yolculuğunun anlamlı bir noktasında mı alıyor?** Zamanlama yalnız satış anına değil, müşterinin sonucuna hizmet etmeli.
4. **Bu bonus müşterime mi özgü, yoksa herhangi bir rakip de aynısını verebilir mi?** Genelse değiştir.
5. **Bonus o kadar güçlü mü ki teklif ana ürün olmadan da satardı?** Öyleyse ana ürün zayıftır. Bonusa yaslanma, ana ürünü düzelt.

Takılmış tekliflerin çoğunda ya hiç bonus yoktur ya da çok sayıda genel bonus vardır. Doğru hamle genellikle şudur: belirli itirazları kapatan 3-5 bonusa in, her birine açık bir ad ver ve savunulabilir değer yaz.
