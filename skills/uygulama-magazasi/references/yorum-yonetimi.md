# Puan İsteme ve Türkçe Yorum Yönetimi

Puan ve yorumlar hem dönüşümü hem arama sıralamasını etkiler (Apple bunu arama rehberinde açıkça söylüyor: https://developer.apple.com/app-store/search/). Bu dosya puanı nasıl isteyeceğini, Türkçe yorumlara nasıl cevap vereceğini ve mağaza dışındaki şikâyetlerle nasıl birlikte çalışacağını anlatır.

Mağaza kuralları Kasım 2026'da aşağıda bağlantısı verilen resmî sayfalardan okundu; yayından önce güncel hâline bak. Bütün kaynaklar İngilizcedir.

## İçindekiler

- Puan isteme
- Cevap ilkeleri
- Türkçe cevap kalıpları
- Abonelik, iptal ve iade şikâyetleri
- Mağaza dışı şikâyetler: Şikayetvar
- Yorumlardan içgörü çıkarma
- Yasal sınırlar

## Puan isteme

**Apple** (https://developer.apple.com/app-store/ratings-and-reviews/):

- Sistemin puan isteme penceresi 365 günde en fazla üç kez gösterilebilir.
- İsteği kullanıcının memnun olduğu anda yap (bir işi, seviyeyi bitirdiğinde); yaptığı işi bölme.

**Google Play** (https://developer.android.com/guide/playcore/in-app-review):

- Kullanıcı uygulamayı yeterince deneyimledikten sonra iste; aşırı isteme.
- Kartı göstermeden önce veya gösterirken soru sorma: "Uygulamayı beğendin mi?" veya "5 yıldız verir misin?" gibi sorular yasak.
- Kartın tasarımını değiştirme, üstüne veya çevresine katman koyma.
- Google gösterim sıklığına kota uygular; kotanın değeri haber verilmeden değişebilir. Bu yüzden API'yi bir "Bizi değerlendir" düğmesine bağlama; kota dolmuşsa düğme boşa çalışır. Düğme koyacaksan kullanıcıyı doğrudan mağaza sayfasına yönlendir.

**İki mağazada da:**

- Puan veya yorum karşılığında ödül, indirim, uygulama içi kredi verme. Google bunu açıkça yasaklıyor (https://support.google.com/googleplay/android-developer/answer/9898684); Apple ücretli, teşvikli, süzülmüş veya sahte geri bildirimle yorumları manipüle etmeye çalışanı geliştirici programından çıkarabileceğini söylüyor (https://developer.apple.com/app-store/review/guidelines/).
- "Memnun musun? Evet → mağazaya, Hayır → destek formuna" gibi yalnız mutlu kullanıcıyı mağazaya gönderen süzgeçler Google'da kartın öncesinde soru sorma yasağına takılır; Apple'da süzülmüş geri bildirim sayılabilir. Memnuniyet anketi yapacaksan bunu puan isteğinden ayrı tut.

**İyi anlar (üç kitleden):**

- **E-ticaret:** Sipariş teslim edildi olarak işaretlendikten sonraki ilk açılışta, sorunsuz teslimatlarda.
- **SaaS / abonelik:** İlk faturayı başarıyla kestikten veya ilk raporu aldıktan sonra.
- **Mobil uygulama:** Yedi günlük seriyi tamamladığında, bir seviyeyi bitirdiğinde.

**Kötü anlar:** Ödeme hatasından, çökmeden veya abonelik ekranından hemen sonra; ilk açılışta.

## Cevap ilkeleri

Google'ın cevap kuralları (https://support.google.com/googleplay/android-developer/answer/138230): Yoruma açık, değerli ve doğru cevap ver; taciz edici, nefret içeren veya küçümseyen içerik yok; talep veya tanıtım yapma; müstehcen içerik ve küfür yok.

İki mağazada da cevap herkese açıktır, kullanıcıya bildirim gider ve kullanıcı yorumunu güncelleyebilir. Cevabı sonra düzenleyebilirsin; yalnız son hâli görünür. Google'ın önerilen cevap özelliği yalnız İngilizce yorumlarda çalışıyor; Türkçe yorumlara cevabı elle yaz.

Bunlara ek olarak:

- **Türkçe ve tutarlı hitap.** Bağlam dosyasındaki **Marka sesi** → **Hitap** ne diyorsa (sen veya siz), bütün cevaplarda onu kullan. Kızgın kullanıcıya "siz" diyen marka mutlu kullanıcıya da "siz" der.
- **Kişiye özel yaz.** Kullanıcının adını (yorumda görünüyorsa) ve şikâyetini an. Aynı kalıbı yüz yoruma yapıştırmak, okuyan herkese görünür.
- **Kısa tut.** İki-dört cümle: teşekkür veya özür, ne yaptığın/yapacağın, gerekiyorsa bir sonraki adım.
- **Kişisel veri isteme.** Herkese açık cevapta e-posta, telefon, sipariş numarası, T.C. kimlik numarası veya kart bilgisi isteme; kullanıcıyı uygulama içi destek veya destek adresine yönlendir. Cevapta kullanıcının kişisel bilgisini de yazma. Kısa özet ve ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`. Hukuki tavsiye değildir.
- **Savunmaya geçme, tartışma.** Kullanıcı haksız olsa bile cevabı gelecekteki okuyucular için yazıyorsun.
- **Düzeltince geri dön.** Şikâyet edilen hata düzeldiyse aynı cevabı güncelle ve sürüm numarasını yaz; kullanıcıya bildirim gider, puanını güncelleyebilir.
- **Önceliklendir.** Önce son 30 günün 1-2 yıldızlı yorumları, sonra çok "faydalı" işareti almış eski olumsuz yorumlar, sonra olumlu yorumlar.

## Türkçe cevap kalıpları

Kalıplar başlangıç noktasıdır; her cevabı yoruma göre uyarla.

### Hata / çökme

**Sen:**
> Merhaba, yaşadığın sorun için özür dileriz. Bu çökmeyi inceliyoruz; bir sonraki güncellemede düzeltmeyi hedefliyoruz. Bu arada Ayarlar > Destek'ten bize yazarsan cihaz modelini ve hatanın ne zaman çıktığını sorup daha hızlı çözebiliriz.

**Siz:**
> Merhaba, yaşadığınız sorun için özür dileriz. Bu çökmeyi inceliyoruz; bir sonraki güncellemede düzeltmeyi hedefliyoruz. Bu arada Ayarlar > Destek bölümünden bize yazarsanız cihaz modelinizi ve hatanın ne zaman çıktığını sorup daha hızlı çözebiliriz.

### Düzeltme sonrası güncelleme

**Sen:**
> Güncelleme: Bu sorunu 4.2 sürümünde düzelttik. Uygulamayı güncelleyip tekrar dener misin? Bildirdiğin için teşekkürler.

**Siz:**
> Güncelleme: Bu sorunu 4.2 sürümünde düzelttik. Uygulamayı güncelleyip tekrar dener misiniz? Bildirdiğiniz için teşekkür ederiz.

### Özellik isteği

**Sen:**
> Öneri için teşekkürler. Toplu fatura kesme en çok istenen özellikler listemizde; geldiğinde "Yenilikler" bölümünde duyuracağız.

### Fiyat veya zam şikâyeti

**Siz:**
> Geri bildiriminiz için teşekkür ederiz. Maliyetlerimizdeki artış nedeniyle fiyatı güncellemek zorunda kaldık. Yıllık plan aylık ödemeye göre daha avantajlı; aboneliğinizi Ayarlar > Abonelik bölümünden istediğiniz zaman değiştirebilir veya iptal edebilirsiniz.

Zam duyurusu ve gerekçesi için `pazarlama:fiyatlandirma`.

### Olumlu yorum

**Sen:**
> Çok teşekkürler! Yedi günlük serini tamamladığını görmek bizi de mutlu etti. Bir önerin olursa uygulama içinden yazabilirsin.

Olumlu yorumlara da cevap ver ama her birine değil; uzun ve ayrıntılı olanları seç.

### Yanlış anlama

**Siz:**
> Merhaba, verilerinizi telefonunuzda saklıyoruz ve izniniz olmadan kimseyle paylaşmıyoruz. Ayrıntıları uygulama içindeki Gizlilik bölümünde ve gizlilik politikamızda bulabilirsiniz.

Böyle bir cevap ancak gerçeği yansıtıyorsa yazılır; gizlilik etiketi ve aydınlatma metniyle çelişen bir güvence verme.

## Abonelik, iptal ve iade şikâyetleri

Mağaza üzerinden satılan aboneliklerde iptal ve iade büyük ölçüde mağazanın akışıyla işler. Cevapta:

- Aboneliğin nereden iptal edildiğini tarif et (iPhone'da Ayarlar'daki Apple hesabı abonelikleri, Android'de Google Play'deki abonelikler); menü adlarını güncel cihazdan kontrol et.
- Mağazanın sunmadığı bir iade sözü verme; iade talebinin mağazaya yapıldığını söyle.
- "İptal için bize e-posta at" gibi iptali zorlaştıran bir yol tarif etme. Türk mevzuatında iptalin üye olunan yoldan daha zor olamayacağı kuralı var. Kısa özet ve ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`. Hukuki tavsiye değildir.

"Habersiz ücret alındı" yorumları çoğalıyorsa sorun cevapta değil, abonelik ekranındadır: deneme süresi, yenileme fiyatı ve hatırlatma için `pazarlama:odeme-duvari`.

## Mağaza dışı şikâyetler: Şikayetvar

Türk kullanıcılar şikâyetlerini mağaza yorumlarının yanında Şikayetvar'a da yazabilir ve uygulamayı indirmeden önce orada arama yapabilir. Şikayetvar'da işletmeler şikâyetlere cevap verebiliyor.

- Uygulamanın adıyla Şikayetvar'ı düzenli tara; mağaza yorumlarındaki temalarla birleştir.
- Aynı kişi iki yerde şikâyet ettiyse iki yerde de cevap ver ve tutarlı ol.
- Mağaza yorumunda ve Şikayetvar'da çözdüğün sorunları ayrı ayrı kapat; çözülmüş şikâyetler sonraki kullanıcıya güven verir.

## Yorumlardan içgörü çıkarma

- Son 3 ayın Türkiye yorumlarını temalara ayır: hata, performans, fiyat, abonelik, eksik özellik, kullanım kolaylığı, destek.
- Her temanın sayısını ve ortalama puanını çıkar; en düşük puanlı ve en sık temadan başla.
- Kullanıcının kullandığı kelimeleri bağlam dosyasının **Müşteri dili** bölümüne ekle; mağaza metni ve anahtar kelime için ham maddedir (bkz. [turkce-anahtar-kelime.md](turkce-anahtar-kelime.md)).
- Çözdüğün büyük bir şikâyeti "Yenilikler" metninde açıkça yaz ("Kayıt sırasında yaşanan çökmeyi düzelttik").
- Apple'da özet puanı yeni sürümde sıfırlayabilirsin; Apple bunu idareli kullanmayı öneriyor ve yazılı yorumların silinmediğini belirtiyor. Büyük bir sorunu çözdüğün sürümde düşün, her sürümde değil.

Kapsamlı kullanıcı araştırması için `pazarlama:musteri-arastirmasi`.

## Yasal sınırlar

- Sahte yorum yazdırmak veya bunun için hizmet satın almak Türkiye'de tüketici yorumlarına ilişkin reklam kurallarına aykırıdır.
- Mağaza yorumlarını reklamda veya mağaza açıklamasında kullanacaksan kaynak mecradaki genel tabloyu yansıtmalı ve satın alması doğrulanmış kişilerden olmalı; ücretsiz uygulama veya deneme kullanıcısının yorumunun bu şartı karşılayıp karşılamadığı hâlâ teyit listesinde ("Gerçek yorumlar için teşvik"). Google Play açıklamada kaynağı belirtilmemiş, isimsiz kullanıcı yorumuna da izin vermiyor.

Kısa özet ve ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` bölüm 11. Hukuki tavsiye değildir.
