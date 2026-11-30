# Marka Sesi

Ses, markanın her yerde nasıl konuştuğudur. Ton ise o sesi belirli bir anda ne kadar açıp kıstığındır. Maaş ödemesi aksamış birine yazılan destek cevabı ile bir lansman paylaşımı aynı sesle, ama çok farklı tonlarla yazılır.

Bağlam dosyası (`.agents/urun-pazarlama.md`), her skill'in okuduğu kısa bir ses özeti tutar. Bu belge, tam profilin nasıl çıkarılacağını, tonun bağlama göre nasıl ayarlanacağını ve diğer skill'lerin bunu nasıl uygulayacağını anlatır.

## Türkçede önce verilecek kararlar

İngilizcede olmayan ama Türkçe metnin sesini ilk cümleden belirleyen kararlar vardır. Profili yazmadan önce bunları netleştir:

- **Hitap: sen mi, siz mi.** En görünür karar budur. "Sen" yakın, genç ve uygulama diline; "siz" saygılı, kurumsal ve geniş yaş aralığına uyar. Asıl hata ikisini karıştırmaktır: aynı ekranda "Hesabını oluştur" ve "Şifrenizi girin" yan yana durmamalı. Kanala göre bilinçli fark varsa (üründe "sen", kurumsal teklifte "siz") bağlam dosyasına yaz.
- **Resmiyet düzeyi.** "Değerli müşterimiz", "Sayın kullanıcımız" gibi kalıplar sesi bir anda resmî yazışmaya çevirir. Markanın bunları hangi bağlamda kullandığına (fatura, hukuki bildirim) ya da hiç kullanmadığına karar ver.
- **İngilizce terimler.** Kitlen "checkout" mu diyor, "ödeme adımı" mı? "Story" mi, "hikâye" mi? Müşterinin kendi kullandığı kelimeyi seç ve her yerde aynı biçimde kullan.
- **Ünlem ve emoji.** Türkçe pazarlama metninde art arda ünlem ve emoji, sesi ucuzlatmanın en hızlı yoludur. Hangi kanalda ne kadar kullanılacağını yaz.

Genel yapay zekâ kokan kalıplar ("sadece X değil, aynı zamanda Y", "X'in gücünü keşfedin", "hayatınızı kolaylaştıracak") ve sade karşılıkları `pazarlama:metin-yazarligi` (henüz yayımlanmadıysa orijinal paketteki `copywriting`) ve `pazarlama:metin-duzeltme` (henüz yayımlanmadıysa orijinal paketteki `copy-editing`) skill'lerinde ele alınır.

## Profili kanıttan çıkar

Toplantıda seçilmiş üç sıfat ("samimi, cesur, uzman") hiçbir şeyi sınırlamaz, çünkü her marka bunları iddia eder. Profili zaten var olan ve işe yaramış metinlerden çıkar.

**Kaynaklar, en güçlüden başlayarak:**

1. **Performans göstermiş metinler.** En yüksek cevap oranını alan e-posta, ölçeklenen reklam, dönüşüm getiren açılış sayfası. Sayılara göre seç; ekibin beğenisi daha zayıf bir sinyaldir.
2. **Kurucunun veya ekibin kendi yazdıkları.** Paylaşımlar, iç notlar, konuşmalar, kendi yazdıkları satış e-postaları ve WhatsApp mesajları. Erken aşamadaki markalar, kimse buna karar vermemiş olsa da genellikle kurucu gibi konuşur.
3. **Satış ve destek konuşmaları.** Ekibin ürünü sesli anlatışı çoğu zaman siteden daha nettir.
4. **Müşteri yorumları ve görüşmeleri.** Bunlar sesten çok kelime dağarcığı verir: alıcının probleme ve sana taktığı adlar. Pazaryeri ve uygulama mağazası yorumları, Şikayetvar kayıtları ve Google yorumları iyi kaynaktır. Bağlam dosyasındaki **Müşteri dili** bölümünü besler.
5. **Asla yazmayacağın metinler.** Bir rakip sayfası ya da yanlış hissettiren bir taslak. Neden yanlış olduğunu söylemek, sesin sınırlarını ortasını tarif etmekten daha hızlı belirler.

**Adımlar:**

1. 10-20 örnek topla; her birine kanalını ve varsa performansını not et.
2. Gözlenebilen özellikleri yaz: cümle uzunluğu, birinci tekil mi çoğul mu ("biz", "ben") yoksa hiç mi, hitap (sen/siz), ne kadar jargon, iddiaların sayıyla mı hikâyeyle mi desteklendiği, mizah var mı ve nerede, kötü haber nasıl veriliyor.
3. 3-5 ses özelliği yaz. Her birinin bir **anlamı**, bir **anlamı değil** kısmı ve örneklerden gerçek bir cümlesi olsun. İşi "anlamı değil" sütunu yapar: kabalığı dışlamayan bir "doğrudan" ya da kesinti duyurusundaki espriyi dışlamayan bir "eğlenceli", hiçbir taslağı değiştirmez.
4. Test et. Profile göre yazılmış etiketsiz bir taslağı bir rakibin metninin yanına koy ve markayı tanıyan birine hangisinin sizin olduğunu sor. Ayırt edemiyorsa özellikler fazla genel.
5. Kullanıcıyla teyit et. Ses, markanın verdiği bir karardır. Örneklerden bir taslak çıkarabilirsin, ama kararı kullanıcı verir.

**Örnek profil** (serbest çalışanlar için kurgusal bir fatura ve tahsilat uygulaması; hitap: sen):

| Özellik | Anlamı | Anlamı değil | Örneklerden cümle |
|---|---|---|---|
| Lafı dolandırmaz | Kısa kelimeler, sıfat yerine sayı, tutarlar TL olarak | Basitleştirilmiş veya belirsiz | "Paranı 30 günde değil, 2 günde alırsın." |
| Serbest çalışanın tarafında | Geç ödeyen müşteriye karşı kullanıcının gözünden bakar | Müşterilerle adını vererek alay etmek | "Geciken ödemelerin peşine biz düşelim, sen işine dön." |
| Para konusunda sakin | Ücreti, aksaklığı ve çözümü dramsız söyler | Soğuk ya da hukuk dili | "Ödemen gecikti çünkü banka bir belge istedi. Göndermen gerekenler şunlar." |
| Nadiren, kuru bir espri | Risk düşükken tek hafif cümle | Faturada, hata mesajında veya geç ödemeyle ilgili herhangi bir yerde espri | "Evet, pijamayla da fatura kesebilirsin." |

## Bağlama göre ton

Özellikleri sabit tut, yoğunluğu değiştir. Markanın yazdığı her bağlam için bir satır doldur.

| Bağlam | Aç | Kıs | Pratik kural |
|---|---|---|---|
| **Destek** | Sakinlik, sade adımlar, sorumluluğu üstlenmek | Mizah, pazarlama iddiaları | Önce cevabı ver. Hata bizdeyse ilk cümlede söyle. |
| **Lansman** | Somutluktan gelen enerji: ne yeni, kimin için, tek bir sayı | Abartı ve sıfatlar | Lansman metni rakibin adı konunca da aynı okunuyorsa fazla geneldir. |
| **Hata ve ürün içi mesajlar** | Ne oldu ve şimdi ne yapılmalı | Suçlama, zekâ gösterisi, özür döngüsü | Ne olduğuna bir cümle, çözüme bir cümle. Biri takılıp kalmışken espri yok. |
| **Satış ve soğuk iletişim** | Eşitler arası, kısa, tek bir istek | Abartı, özellik listesi | Bir işletmecinin başka bir işletmeciye yazdığı gibi yaz. Hitap markanın genelinden farklıysa (ör. soğuk e-postada "siz") bu bilinçli olsun. |
| **Sosyal medya** | Görüş, kişilik, kurucunun sesi | Kurumsal çekingenlik | Markanın en rahat olduğu yer, ama yine özelliklerin içinde. |
| **WhatsApp ve DM** | Hız, kısa cümle, gerçek bir insan sesi | Uzun paragraflar, otomatik mesaj kokusu, toplu mesaj kalıbı | Müşteri bir soru sorduysa ilk mesaj cevaptır, kampanya değil. |
| **Fatura, hukuki metin, kesinti duyurusu** | Kesinlik | Kişilik | Tam tutar, tarih ve sonraki adım. Ses yalnız sadelikte görünür. |

## Önce ve sonra

Aynı kurgusal marka. "Önce" sürümleri sıradan bir taslağın nasıl göründüğünü, "sonra" sürümleri profilin ve ton satırının uygulanmış hâlini gösterir.

**Lansman duyurusu**
- Önce: "Fatura süreçlerinizi kolaylaştırmak için tasarlanan, güçlü yeni otomatik hatırlatma özelliğimizi duyurmaktan heyecan duyuyoruz!"
- Sonra: "Faturalar artık kendi peşine düşüyor. Hatırlatmaları aç; geciken müşterine 3., 7. ve 14. günde senin e-posta adresinden, senin cümlelerinle hatırlatma gitsin."

**Destek cevabı**
- Önce: "Bizimle iletişime geçtiğiniz için teşekkür ederiz. Yaşanan aksaklıktan dolayı özür dileriz. Ekibimiz konuyu inceliyor."
- Sonra: "Ödemenin salı günü hesabına geçmesi gerekiyordu. Banka vergi levhanı istediği için takıldı; bunu sana önceden söylemeliydik. Buradan yükle, para aynı gün hesabına geçsin."

**Hata mesajı**
- Önce: "Hata: Geçersiz giriş. Lütfen tekrar deneyiniz."
- Sonra: "Müşterinin e-posta adresinde yazım hatası var (gmial.com). Düzeltince faturayı gönderiyoruz."

**Satış e-postası girişi**
- Önce: "Umarım iyisinizdir. Yenilikçi fatura çözümümüzü sizlere tanıtmak için yazıyorum."
- Sonra: "İki yeni serbest çalışanla anlaştığınızı gördüm. Daha çok proje genelde daha çok fatura takibi demek. Bunu nasıl çözdüğümüze 10 dakika bakmak ister misiniz?"

## Kelimeler

Genel yapay zekâ kokan kelimeler ve sade karşılıkları metin yazarlığı ve metin düzeltme skill'lerinde zaten var (bkz. yukarıdaki "Türkçede önce verilecek kararlar"). Marka kelime listesi yalnız bu markaya özgü terimler içindir:

| Liste | İçine ne girer | Örnek |
|---|---|---|
| **Sahip olduğumuz terimler** | Ürünün bir şeye verdiği ad; her yerde aynı biçimde kullanılır | "Tahsilat", asla "para çekme" veya "transfer" değil |
| **Müşteri kelimeleri** | Alıcının probleme taktığı adlar; yorumlardan ve görüşmelerden | "Fatura kovalamak", "60 gün vade derdi" |
| **Asla kullanma** | Sesi bozan kelimeler, gerekçesiyle | "Sorunsuz" (bizde de sorun çıkıyor ve bunu söylüyoruz); "hiç durmadan çalış" (kullanıcılarımız bu kültürden yorgun) |
| **Kaçınılacak kategori kelimeleri** | Her rakibin kullandığı, seni onlara benzeten terimler | "Hepsi bir arada finans platformu" |

Her "asla kullanma" kelimesinin yanında gerekçesini tut. Gerekçesiz liste ya görmezden gelinir ya da aşırı uygulanır.

## Kişisel ses

Belirli bir kişi adına yazarken (kurucunun paylaşımları, bir yöneticinin e-postaları, genel müdürün lansman notu) o kişi için ayrı, kısa bir profil tut ve marka profilinden önce onu oku. Şunları kaydet:

- Mesajlara nasıl başlayıp nasıl bitirdiği
- Cümle alışkanlıkları (uzunluk, yarım cümleler, sorular, sevdiği ifadeler)
- Hitabı (sen/siz) ve bunun kişiye göre değişip değişmediği
- Emoji, noktalama ve biçimlendirme alışkanlıkları
- Sık gönderdiği mesaj türleri için kalıplar
- Asla söylemedikleri

Bunu yaklaşık her çeyrek kişinin son yazdıklarından tazele ve taslaklarına yaptığı düzeltmeleri ekle. O düzeltmeler, elde edebileceğin en doğru ses verisidir. Bu profilleri bağlam dosyasının yanında tut, örneğin `.agents/ses/<kisi>.md`. Profilde kişinin ses alışkanlıkları durur; telefon, e-posta gibi kişisel veriler girmez.

## Diğer skill'ler bunu nasıl uygular

- **Metin üreten skill'ler** (`pazarlama:metin-yazarligi`, `pazarlama:eposta-akislari`, `pazarlama:sosyal-medya`, `pazarlama:reklam-kreatifi`, `pazarlama:soguk-eposta`, `pazarlama:lansman`; henüz yayımlanmadıysa orijinal paketteki `copywriting`, `emails`, `social`, `ad-creative`, `cold-email`, `launch`): Yazmadan önce hitabı, özellikleri ve kanalın ton satırını okur. Taslağı teslim etmeden önce her özelliğin "anlamı değil" sütununa karşı kontrol eder.
- **`pazarlama:metin-duzeltme`**: Ses turunda taslağı genel zevke göre değil, profile göre değerlendirir. Bir özelliği bozan satırları işaretler ve hangisini bozduğunu söyler. Hitap karışıklığı da bu turda yakalanır.
- **Marka sesi incelemesinin çıktısı:** Önce düzeltilmiş metin, sonra her değişiklik için hangi özelliğe veya ton kuralına hizmet ettiğini söyleyen bir satır. Değişiklik sıradan bir yazım ya da bilgi düzeltmesiyse bu satırı atla.
- **Örnekler profille çeliştiğinde:** En iyi performans gösteren metinler profili hep aynı biçimde bozuyorsa muhtemelen yanlış olan profildir. Bunu kullanıcıya söyle, bağlam dosyasındaki **Öğrenilenler** bölümüne yaz ve kullanıcı kabul ederse profili güncelle.

---

*Bağlama göre ton, kelime listeleri ve kişiye özel ses rehberleri, Wispr Flow'un MIT lisansıyla [skills-marketing-library](https://github.com/retieedra-profound/skills-marketing-library) içinde yayımladığı brand-voice skill'inden uyarlanmıştır (İngilizce). Orijinal pakette yeniden yazılıp genişletilmiş, burada Türkçeye ve Türkiye'ye uyarlanmıştır.*
