# Türkçe Anahtar Kelime Araştırması

Türkçe mağaza araması İngilizceden üç noktada ayrılır: kullanıcılar sık sık Türkçe karakter kullanmadan yazar, Türkçe eklerle çekimlenen bir dildir ve bazı kategorilerde İngilizce terimler Türkçesinden çok aranır. Bu dosya bu üç konuyu nasıl araştırıp test edeceğini anlatır.

**Önemli:** Apple ve Google, Türkçe karakterli ve karaktersiz yazımları ("öğrenci" / "ogrenci") veya ekli hâlleri ("tarif" / "tarifleri") nasıl eşleştirdiklerini resmî belgelerinde açıklamıyor. Aşağıdakiler mağaza davranışı hakkında kesin bilgi değil, **test etmen gereken yöntemlerdir**. Bir mağazanın bugün iki yazımı aynı saydığını görmen, yarın da öyle olacağı anlamına gelmez; düzenli tekrar test et.

## İçindekiler

- 1. Tohum listesi
- 2. Varyant tablosu
- 3. Eşleşme testi
- 4. Yerleştirme
- 5. Apple anahtar kelime alanında bayt bütçesi
- 6. Ekler ve çoğul
- 7. İngilizce terimler ve kısaltmalar
- 8. Büyük harf ve İ/ı
- 9. Takip

## 1. Tohum listesi

Kelime adaylarını şu kaynaklardan topla:

- **Bağlam dosyası:** `.agents/urun-pazarlama.md` → **Müşteri dili** ve **Problemler ve acı noktaları**. Kullanıcının derdini anlattığı kelimeler en iyi adaylardır.
- **Mağaza arama önerileri:** Türkiye hesabı ve Türkçe dille açılmış bir cihazda App Store ve Google Play arama kutusuna kelimenin ilk harflerini yaz, çıkan önerileri not et. Hem Türkçe karakterli hem karaktersiz yazarak dene.
- **Rakip sayfaları:** Türkiye vitrinindeki rakiplerin adları, alt başlıkları, kısa açıklamaları.
- **Kullanıcı yorumları:** Kendi ve rakip uygulamaların Türkçe yorumlarında kullanıcının uygulamayı nasıl tarif ettiği ("faturayı telefondan kesiyorum", "namaz vakti uygulaması").
- **Arama motoru verisi:** Google Trends (Türkiye filtresiyle) ve Google Ads Anahtar Kelime Planlayıcı. Bunlar web aramasıdır, mağaza araması değildir; yalnız yön gösterir.
- **Kendi arama terimi raporların:** Apple Ads kampanyası çalıştırıyorsan arama terimi raporları, kullanıcıların gerçekte ne yazdığını gösterir. Play Console'un edinim raporlarında da yükleme getiren arama terimleri görülebilir; menü adlarını güncel panelden kontrol et.

## 2. Varyant tablosu

Her tohum kelime için olası yazımları tek tabloda topla. Üç kitleden örnek:

| Kitle | Doğru yazım | Türkçe karaktersiz | Ekli / öbek hâli | İngilizce / kısaltma |
|---|---|---|---|---|
| E-ticaret | alışveriş | alisveris | alışveriş sitesi, alışverişte indirim | shopping |
| E-ticaret | ikinci el | ikinci el | ikinci el eşya, 2. el | - |
| E-ticaret | kargo takip | kargo takip | kargo takibi, kargom nerede | - |
| SaaS / abonelik | ön muhasebe | on muhasebe | ön muhasebe programı | - |
| SaaS / abonelik | e-Fatura | efatura, e fatura | e-Fatura kesme, fatura kes | - |
| SaaS / abonelik | stok takibi | stok takibi | stok takip programı | - |
| Mobil uygulama | İngilizce öğren | ingilizce ogren | İngilizce öğrenme, kelime ezberleme | english |
| Mobil uygulama | kalori sayacı | kalori sayaci | kalori hesaplama, diyet listesi | calorie |
| Mobil uygulama | şifre yöneticisi | sifre yoneticisi | şifre kaydetme | password manager |
| Mobil uygulama | müzik | muzik | müzik dinle, şarkı indir | music |

Not: "e-Fatura" gibi kısa çizgili terimlerde kullanıcı çizgiyi atlayabilir ("efatura") veya boşluk koyabilir ("e fatura"); bunları da varyant olarak test et.

## 3. Eşleşme testi

Her varyant çifti için şunu yap:

1. Türkiye vitrinine bağlı, dili Türkçe bir cihazda (Apple'da Türkiye hesabı, Google Play'de Türkiye'de kayıtlı hesap) iki yazımı ayrı ayrı ara.
2. İlk 10 sonucu ve arama önerilerini kaydet.
3. Sonuçlar neredeyse aynıysa mağaza iki yazımı muhtemelen aynı sayıyor; yalnız doğru yazımı kullanmak yeterli olabilir.
4. Sonuçlar belirgin farklıysa iki yazım ayrı aranıyor olabilir; karaktersiz yazımın arama önerilerinde çıkıp çıkmadığına (yani gerçekten aranıp aranmadığına) bak.
5. Aynı testi ekli hâller için yap ("tarif" / "tarifleri", "kalori" / "kalori hesaplama").
6. Sonucu tarihle birlikte not et. Kişiselleştirme sonuçları etkileyebilir; mümkünse iki farklı hesapla tekrarla.

Ücretli ASO araçları Türkiye vitrinini destekliyorsa iki yazımın sıralamalarını ayrı ayrı takip et; aracın Türkçe karakterleri doğru işleyip işlemediğini de kontrol et.

## 4. Yerleştirme

**Görünen metin her zaman doğru Türkçe yazımla yazılır.** Ad, alt başlık, Google Play kısa ve uzun açıklaması, ekran görüntüsü yazıları ve yorum cevaplarında "ogrenci", "sifre" gibi yazımlar özensiz görünür, güveni ve dönüşümü düşürür. Google Play'de varyantları metne yapay biçimde serpiştirmek, Google'ın yasakladığı tekrarlayan veya alakasız anahtar kelime kullanımına da girebilir.

**Apple anahtar kelime alanı gizlidir.** Karaktersiz bir varyantı yalnız şu durumda bu alana koy: eşleşme testi iki yazımın farklı sonuç verdiğini ve karaktersiz yazımın gerçekten arandığını gösterdiyse. Test aynı sonucu gösteriyorsa varyant baytları boşa harcar.

**Google Play'de gizli alan yoktur.** Karaktersiz yazımı görünen metne koymak yerine, doğru yazımla doğal bir metin kur ve özel mağaza sayfası (arama kelimesine göre hedefleme) gibi araçları değerlendir.

**Huawei AppGallery:** Hangi alanların aramada kullanıldığını resmî belgelerde doğrulayamadık; aynı ilkeyle doğru yazımı esas al ve test et.

## 5. Apple anahtar kelime alanında bayt bütçesi

Apple anahtar kelime alanı 100 bayttır. UTF-8 kodlamada ı, ğ, ş, ç, ö, ü harfleri ikişer bayt tutar:

| Kelime | Harf | Bayt |
|---|---|---|
| ogrenci | 7 | 7 |
| öğrenci | 7 | 9 |

Bir yemek tarifi uygulaması için örnek (ad ve alt başlıkta "yemek" ve "tarif" zaten geçtiği için burada tekrarlanmıyor):

```
mutfak,çorba,tatlı,kek,pasta,diyet,vegan,pratik,akşam,kahvaltı,hamur işi,menü,börek,salata
```

Bu satır 90 karakter ama 97 bayttır; karakter sayacına bakarak "10 karakter yerim var" diye düşünürsen sınırı aşarsın. Hesabı bayt üzerinden yap ve App Store Connect'in sayacıyla doğrula.

Bayt kurallarını kısaca toparla:

- Virgülden sonra boşluk bırakma; boşluk da bayt yer.
- Ad, alt başlık ve kategoride geçen kelimeleri tekrarlama.
- "ve", "ile", "için", "en", "uygulama" gibi kelimeler bayt harcar, değer katmaz.
- Rakip uygulama ve şirket adı, izinsiz marka ve ünlü adı yazma; Apple izin vermiyor.

## 6. Ekler ve çoğul

Apple, eklediğin bir kelimenin çoğulunu tekrar saydığını İngilizce bir örnekle anlatıyor ("climb" / "climbs"). Türkçe çoğul ekinin (-lar/-ler), iyelik ve hâl eklerinin ("tarifi", "tarifleri", "tariflerde") aynı şekilde eşleşip eşleşmediğini Apple açıklamıyor. Google Play'in Türkçe ekleri nasıl işlediği de belgelenmemiş.

Pratik yaklaşım:

- Anahtar kelime alanına kökü veya en çok aranan hâli yaz ("tarif"). Ekli hâlleri ayrıca ekleme; önce eşleşme testiyle ekli hâlin ayrı sonuç verip vermediğine bak.
- Kullanıcı genellikle ekli bir öbek yazıyorsa ("kargo takibi", "kalori hesaplama") öbeğin kendisini test et; bazen ekli öbek tek başına kökten daha çok aranır.
- Google Play açıklamasında Türkçe doğal olarak farklı ekli hâlleri içerir; aynı kelimeyi zorla tekrarlamak yerine doğal cümle kur.

## 7. İngilizce terimler ve kısaltmalar

Bazı kategorilerde Türk kullanıcı İngilizce terimi daha çok yazar: "vpn", "pdf", "qr", "fitness", "to do", "podcast", "AI", "chat". Arama önerilerinde İngilizce terim öne çıkıyorsa bunu da hedefle. Apple'da Türkiye vitrininin varsayılan dili İngilizce (Birleşik Krallık) olduğundan bu terimleri o yerelleştirmenin alanına koymayı da test edebilirsin; bir vitrinde iki dilin birlikte arandığını Apple belgelemiyor, sonucu ölç.

Türkçe ve İngilizce terim aynı şeyi anlatıyorsa (ör. "şifre yöneticisi" / "password manager"), hangisinin arama önerisinde çıktığına ve rakiplerin hangisini kullandığına göre karar ver.

## 8. Büyük harf ve İ/ı

Türkçede "i"nin büyüğü "İ", "ı"nın büyüğü "I"dır. Ekran görüntüsü yazılarında veya marka adında büyük harf kullanırken yazılımın Türkçe kurala göre büyüttüğünü kontrol et; "İngilizce" kelimesinin "INGILIZCE" diye çıkması özensiz görünür. Google Play, marka adının parçası değilse adda TAMAMI BÜYÜK HARF kullanılmasına zaten izin vermiyor. Anahtar kelime alanını küçük harfle yaz.

"ı" ile "i" ayrı harflerdir: "sınav" karaktersiz yazıldığında "sinav" olur ve başka bir kelimeye benzeyebilir. Bu tür kelimelerde eşleşme testini mutlaka yap.

## 9. Takip

- Varyant tablosunu ve eşleşme testi sonuçlarını tarihleriyle bir dosyada tut (ör. bağlam dosyasının **Öğrenilenler** bölümü).
- Mağaza algoritmaları değişir; testi 2-3 ayda bir ve her büyük metin değişikliğinden sonra tekrarla.
- Bir varyant eklediğinde veya çıkardığında sıralamayı ve indirmeyi en az 2-4 hafta izle; aynı anda birden fazla değişiklik yaparsan hangisinin etki ettiğini bilemezsin.
