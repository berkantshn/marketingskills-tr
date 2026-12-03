# WhatsApp Business Platform Rehberi

Orijinal paketteki WhatsApp referansının Türkiye uyarlaması. Platformla ilgili bilgiler Meta'nın resmî geliştirici belgelerinden alındı ve Kasım 2026'da kontrol edildi; her bilginin yanında kaynağı var (İngilizce). **Meta fiyatları, şablon kurallarını ve limitleri sık değiştirir. Bir müşteriye maliyet söylemeden veya akış kurmadan önce Meta'nın güncel belgesini kontrol et.**

Türk mevzuatı açısından WhatsApp tanıtımının da önceden onay gerektirdiği varsayılmalı, ama İYS'deki karşılığı hâlâ belirsiz; aşağıdaki "İzin ve ret" bölümünü atlama.

## İçindekiler
- WhatsApp mı, SMS mi?
- Uygulama mı, platform mu?
- 24 saatlik müşteri hizmetleri penceresi
- Şablon kategorileri
- İzin ve ret (Meta kuralları ve Türkiye)
- Kalite ve mesaj limitleri
- Fiyatlandırma
- WhatsApp'a tıklatan reklamlar
- Satış kanalı olarak WhatsApp
- Mesaj biçimleri
- Akış örnekleri
- Kaynaklar

---

## WhatsApp mı, SMS mi?

Türkiye'de birçok işletme sipariş, randevu ve destek için WhatsApp numarası verir; müşteri de çoğu zaman oradan yazmayı bekler. Bu yüzden Türkiye'de soru çoğu zaman "WhatsApp mı, SMS mi?" değil, "hangi mesaj hangi kanaldan?" olur.

| Durum | Daha uygun | Neden |
|---|---|---|
| Görsel, düğme veya ürün listesi içeren mesaj | **WhatsApp** | Zengin biçimler hazır; SMS'te bu ancak bağlantıyla olur |
| İki yönlü satış veya destek yazışması | **WhatsApp** | Sohbet geçmişi, hızlı yanıt düğmeleri, temsilciye aktarma |
| Instagram ve Facebook reklamları ana müşteri kaynağıysa | **WhatsApp** | WhatsApp'a tıklatan reklam ücretsiz bir pencere açar (aşağıda) |
| Doğrulama kodu, kısa ve tek yönlü bildirim | **SMS** (veya WhatsApp doğrulama şablonu) | Her telefonda çalışır, kurulum basit |
| Kampanya duyurusu, onaylı geniş liste | İkisi de; maliyeti ve izni karşılaştır | WhatsApp pazarlama mesajı her teslimde ücretlidir; SMS'te İYS onayı gerekir |
| Yurt dışına da satış | İkisi birden | ABD numaralarına WhatsApp pazarlama şablonu şu an teslim edilmiyor (kaynak: per-user limits belgesi, aşağıda) |

Aynı kişiye aynı gün aynı mesajı hem SMS hem WhatsApp ile gönderme.

---

## Uygulama mı, platform mu?

- **WhatsApp Business uygulaması**: Ücretsiz, elle kullanılır. İşletme profili, ürün ve hizmet kataloğu, karşılama ve "şu an uzaktayım" mesajları sunar (https://whatsappbusiness.com/products/business-app/, İngilizce). Tek kişinin veya küçük bir ekibin yanıt verdiği işletmeye yeter; otomasyon ve büyük gönderim için yapılmamıştır.
- **WhatsApp Business Platform (Cloud API)**: Programla gönderim, şablonlar, webhook'lar (olay bildirimleri), otomasyon. Meta'ya doğrudan veya bir çözüm ortağı (BSP, Business Solution Provider) üzerinden bağlanılır.

Çözüm ortağı seçerken: mevcut sisteminle (e-ticaret altyapısı, CRM, destek aracı) entegrasyon, kodsuz akış kurucu, Türkçe destek, verinin nerede işlendiği ve Meta ücretinin üstüne eklenen platform ücreti. Orijinal paket uluslararası ortaklardan Twilio, Infobip, Sinch, Bird, Wati, respond.io gibi adlar sayar; Türkiye'deki toplu SMS sağlayıcılarından bazıları da WhatsApp erişimi sunabilir. Hizmeti, sağlayıcının kendi sayfasından ve Meta'nın çözüm ortağı listesinden teyit et (`tools/TURKIYE.md` → "SMS ve WhatsApp").

---

## 24 saatlik müşteri hizmetleri penceresi

- Müşteri sana yazdığında (veya aradığında) 24 saatlik bir pencere açılır. Müşterinin her yeni mesajı süreyi baştan başlatır.
- Pencere açıkken şablon dışı (serbest metin, görsel, düğme, liste) mesaj gönderebilirsin.
- Pencere kapalıyken yalnız onaylı **şablon** gönderilebilir.

Kaynak: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing (İngilizce).

Akışları buna göre kur. Sepeti terk etmiş birine bir saat sonra gidecek hatırlatma neredeyse her zaman pencerenin dışındadır, yani onaylı şablon olmalıdır.

---

## Şablon kategorileri

| Kategori | Ne girer | Örnek |
|---|---|---|
| **Pazarlama (marketing)** | Tanıtım, satış, yeniden hedefleme, uygulama tanıtımı, ilişki kurma | İndirim, yeni ürün, stoğa giren ürün, **sepet hatırlatması**, geri kazanım |
| **Hizmet (utility)** | Kullanıcının işlemine veya isteğine bağlı, tanıtım ve ikna amacı taşımayan; ya da kullanıcı için zorunlu olan | Sipariş onayı, kargo bilgisi, bakiye uyarısı, belirli bir siparişe dair anket |
| **Kimlik doğrulama (authentication)** | Yalnız tek kullanımlık kod | Giriş ve doğrulama kodu |

Sık takılınan kurallar:

- **Sepet hatırlatması pazarlamadır**, kullanıcı hatırlatma istemiş olsa bile.
- **Karışık içerik pazarlama sayılır.** İçinde indirim olan sipariş güncellemesi veya kupon içeren anket pazarlama şablonudur. Yalnız değişkenden ya da genel bir selamdan oluşan belirsiz şablonlar da pazarlamaya düşer.
- **Kategori değişikliği.** Hizmet olarak gönderdiğin şablonu Meta pazarlama sayarsa kategorisini değiştirir; genellikle bir gün önceden haber verir, daha önce uyarı almış işletmelerde değişiklik anında olur. Yanlış kategori ısrarla sürerse kısıtlamalar ağırlaşır.
- **Kimlik doğrulama şablonları** Meta'nın hazır şablonlarından kurulur; bağlantı, görsel ve emoji içeremez.

Kaynak: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-categorization (İngilizce).

Bu ayrım Türk mevzuatındaki bilgilendirme / ticari ileti ayrımına benzer ama aynı şey değildir: Meta'nın "hizmet" saydığı bir şablon da, içine tanıtım girerse Türk mevzuatında ticari ileti olur.

**Şablonun yapısı:** İsteğe bağlı başlık (metin, görsel, video, belge), değişkenli gövde (`{{1}}` gibi), isteğe bağlı alt bilgi (çoğu zaman ret satırı) ve isteğe bağlı düğmeler. Şablonu onaya gönderirken her değişken için gerçekçi örnek değer yaz; belirsiz örnekler reddin sık sebebidir.

---

## İzin ve ret (Meta kuralları ve Türkiye)

### Meta'nın kuralı

Meta, kişiye WhatsApp'tan yazmadan önce izin (opt-in) alınmasını ister. İzin metni, kişinin **o işletmeden** mesaj almayı kabul ettiğini açıkça söylemeli ve işletmenin adını içermeli. Meta'ya göre izin WhatsApp'a özel olmak zorunda değildir, ama yerel mevzuata uyulmalıdır. İzin site formu, SMS, telefon (sesli yanıt sistemi), yüz yüze veya kâğıt formla alınabilir. Meta, sipariş güncellemeleri ve kampanyalar gibi kategoriler için ayrı izin almayı önerir; ret yolunu açıkça anlatmayı ve ret taleplerine uymayı ister. Kalitesi uzun süre düşük kalan işletmenin gönderimi sınırlanır.

Kaynak: https://developers.facebook.com/documentation/business-messaging/whatsapp/getting-opt-in (İngilizce).

### Türkiye'de durum

Mevzuat ticari iletinin gönderildiği araçları açık uçlu sayar; telefon numarasına WhatsApp'tan gönderilen tanıtımın önceden onay kuralı dışında kaldığını söyleyen resmî bir metin yok, metin kuralın uygulanacağı yönünde okunmaya elverişli. İYS ise onayları yalnız sesli arama, kısa mesaj ve e-posta kanalları için tutar; WhatsApp onayının İYS'de hangi kanal onayıyla karşılanacağı ve İYS kontrolünün nasıl yapılacağı hâlâ netleşmedi. Bu belirsizlik giderilene kadar güvenli yol:

1. WhatsApp tanıtım mesajları için **ayrı, açık bir izin** al. İzin metninde işletmenin adı ve "WhatsApp" geçsin; kutu boş başlasın; satın alma veya üyelik bu izne bağlanmasın.
2. Sipariş ve randevu bilgileri (hizmet) ile kampanyalar (pazarlama) için ayrı kutu kullan.
3. Ticari iletide aranan unsurları (gönderen kimliği, iletişim bilgisi, kolay ret yolu) WhatsApp şablonuna da koy.
4. İzin kayıtlarını (zaman, kaynak, gösterilen metin) sakla.

Ayrıntı ve güncel durum: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 3 ve `references/teyit-gerekenler.md`. Hukuki tavsiye değildir.

**KVKK:** Telefon numarası ve yazışma içeriği kişisel veridir. WhatsApp Business Platform'u ve çoğu çözüm ortağını kullanmak verinin yurt dışında işlenmesi anlamına gelebilir; yurt dışındaki bir sunucuda tutulan veya oradan erişilebilen müşteri verisi kural olarak yurt dışına aktarım sayılır. Aydınlatma metninde bunu belirt ve yurt dışı aktarım şartlarını (ör. standart sözleşme) hukukçunla değerlendir (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; hukuki tavsiye değildir).

**Örnek ödeme sayfası izni (işaretsiz başlar):**

> [ ] [Marka]'nın kampanya ve indirimlerini WhatsApp'tan almak istiyorum. İstediğim zaman mesajdaki "Kampanyaları durdur" düğmesiyle çıkabilirim.

> [ ] Sipariş ve kargo bilgilerimi WhatsApp'tan almak istiyorum.

### Ret

- Her pazarlama şablonuna "Kampanyaları durdur" gibi bir hızlı yanıt düğmesi veya "Kampanya almamak için DURDUR yaz" alt bilgisi koy.
- Ret geldiğinde CRM'de hemen işaretle ve bütün pazarlama şablonlarını durdur.
- Bir kez teyit gönder: "[Marka] kampanya mesajları durduruldu. Yeniden almak için BASLAT yaz."
- Ayrı izin verdiyse sipariş ve kargo bilgilerini göndermeye devam et.

Kolay ret seni korur: Çıkmanın tek yolu "Engelle" düğmesiyse insanlar engeller ve engellemeler kalite puanını düşürür.

---

## Kalite ve mesaj limitleri

**Mesaj limiti**, müşteri hizmetleri penceresi dışında 24 saat içinde şablonla ulaşabileceğin farklı kişi sayısıdır. Limit telefon numarası başına değil, işletme portföyü (business portfolio) başına tutulur; tek bir yoğun numara bütün portföyün hakkını tüketebilir.

- Yeni portföy 250 kişiyle başlar.
- 2.000'e çıkmanın yolları: işletme doğrulaması, seni bağlayan çözüm ortağının doğrulaması veya 30 gün içinde kaliteli şablonlarla 2.000 farklı kişiye pencere dışı mesaj teslim etmek. Meta ardından kaliteyi inceleyip onaylar veya reddeder.
- Sonraki kademeler 10.000, 100.000 ve sınırsız; son 7 günde mevcut limitinin en az yarısını kaliteli mesajlarla kullandıysan kademe kendiliğinden artar.

Kaynak: https://developers.facebook.com/documentation/business-messaging/whatsapp/messaging-limits (İngilizce).

**Kişi başına pazarlama sınırı:** WhatsApp, bir kişinin tüm işletmelerden alacağı pazarlama şablonu sayısını, kişinin bu mesajları okuma eğilimine göre sınırlayabilir. Teslim edilmeyen mesaj 131049 hata koduyla döner; aynı kişiye en az 24 saat yeniden deneme. Kişi pazarlama mesajına yanıt verip pencere açtıysa pencere içindeki pazarlama mesajları bu sınıra sayılmaz.

Kaynak: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/marketing-templates/per-user-limits/ (İngilizce).

**Yeni numarayı ısıtma:**
1. Önce işletme doğrulamasını tamamla; ardından gerçek limitini WhatsApp Manager'dan kontrol et.
2. İlk şablonları sıcak kitleye gönder: son 30 günde alışveriş yapanlar, sana yazmış olanlar.
3. Numara sağlıklı kaldıkça hacmi 1-2 haftada artır.
4. Büyük gönderimleri bir anda değil, saatlere yayarak yap.
5. Her kampanyadan sonra WhatsApp Manager'daki engelleme sebeplerine bak.

---

## Fiyatlandırma

- Meta, 1 Temmuz 2025'ten beri **mesaj başına** ücret alıyor. Ücret yalnız teslim edilen işletme mesajı için alınır; tutar mesaj kategorisine ve alıcının ülke koduna (pazar) göre değişir. Türkiye (+90) ücret tablosunda ayrı bir pazardır. Müşterinin sana yazdığı mesaj ücretsizdir.
- **Ücretli mesajlar:** Pazarlama, hizmet ve kimlik doğrulama şablonları; şablon dışı mesajlarda servis mesajları (service: pencere içinde şablonsuz yanıtlar) ve Meta'nın yapay zekâ temsilcisi (Meta Business Agent) mesajları.
- **Servis mesajları:** 1 Kasım 2024'ten beri ücretsizdi. 1 Ekim 2026'dan itibaren her işletme telefon numarasına ayda 1.000 ücretsiz servis mesajı tanınır; sonrakiler ücretlidir. Kullanılmayan hak devretmez.
- **Pencere içindeki hizmet şablonları:** 1 Temmuz 2025'ten 1 Ekim 2026'ya kadar ücretsizdi; 1 Ekim 2026'dan itibaren ücretli.
- **Hacim kademeleri:** Hizmet ve kimlik doğrulama şablonlarında aylık hacim arttıkça birim ücret düşer; kademeler pazar ve kategori bazında, ayda bir sıfırlanır. Pazarlama şablonlarında hacim kademesi yok.
- **Ücretsiz giriş penceresi:** Aşağıdaki "WhatsApp'a tıklatan reklamlar" bölümüne bak.

Kaynak: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing (İngilizce). Güncel birim ücretleri Meta'nın ücret tablosundan veya çözüm ortağının fiyat listesinden al (ortağın listesi Meta ücretine kendi payını ekler). Akışı kurmadan önce "kurtarılan sipariş başına maliyet"i hesapla.

Eski hesapların "yanıtlar ücretsiz" varsayımıyla yapıldıysa yeniden hesapla: Ayda 1.000'i aşan destek yazışmaları ve pencere içindeki sipariş güncellemeleri artık ücretli.

---

## WhatsApp'a tıklatan reklamlar

Facebook ve Instagram'daki WhatsApp'a tıklatan (Click to WhatsApp) reklamlar, tıklayan kişiyle WhatsApp sohbeti açar.

**Ücretsiz giriş penceresi:** Kişi reklamdan Android veya iOS WhatsApp uygulamasıyla yazdığında (masaüstü ve web hariç) ve sen müşteri hizmetleri penceresi içinde yanıt verdiğinde, bu yanıt ücretsizdir ve bir ücretsiz giriş penceresi açar. Meta'ya göre bu pencere 7 güne kadar açık kalabilir; bu sürede pazarlama, hizmet ve kimlik doğrulama şablonları ile servis mesajları ücretlendirilmez, Meta Business Agent mesajları ücretli kalır. Kaynak: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing (İngilizce). Pencerenin gerçek bitişini teslim verilerinden kontrol et, en uzun süreyi varsayma.

Nasıl kullanılır:

1. **Reklamı yazışmak için bir sebebe bağla:** beden önerisi, fiyat teklifi, randevu, kod alma.
2. **İlk mesajı hazır doldur:** "Merhaba, hoş geldin indirimimi almak istiyorum."
3. **Hızlı ve düğmeli yanıt ver:** 2-3 yönlendirme sorusu, hızlı yanıt düğmeleriyle.
4. **Pencere açıkken satışı tamamla veya temsilciye aktar:** ödeme bağlantısı, randevu bağlantısı veya canlı temsilci.
5. **Sohbet içinde ayrıca pazarlama izni iste**, sonraki kampanyaları şablonla gönderebilmek için. Reklamdan yazmış olmak kampanya izni anlamına gelmez.

Reklam kurgusu için `pazarlama:reklam-yonetimi`.

---

## Satış kanalı olarak WhatsApp

Türkiye'de birçok küçük işletme (butik, ev yemeği, kuaför, kurs, yerel hizmet) siparişi doğrudan WhatsApp'tan alır. Bu kanalı düzenli işletmek için:

- **Katalog:** Ürün ve hizmetleri fiyatlarıyla WhatsApp kataloğuna koy; müşteri sormadan fiyatı görsün. Fiyat KDV dâhil ve TL olsun (`pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`).
- **Ödeme:** Sohbette havale bilgisi yazmak yerine sanal POS ödeme bağlantısı gönder (iyzico, PayTR, Param gibi; `tools/TURKIYE.md` → "Ödeme ve abonelik"). Hem güvenli hem kayıtlı olur.
- **Mesafeli satış yükümlülükleri:** WhatsApp'tan yapılan satış da mesafeli satıştır. Ön bilgilendirme, sözleşme ve cayma hakkı bilgisini müşteriye ödeme öncesinde ilet (ödeme sayfası bu işi görebilir). Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`. Hukuki tavsiye değildir.
- **Sipariş onayı ve kargo:** Platform kullanıyorsan bunları hizmet şablonuyla gönder; içine kampanya ekleme, yoksa şablon pazarlamaya döner ve Türk mevzuatında ticari ileti olur.
- **Hazır yanıtlar ve takip:** Sık sorulan sorulara (kargo süresi, beden, iade) hazır yanıt metni yaz; yazışmaları "yeni sipariş / ödeme bekliyor / kargoda" diye takip et. Uygulamanın veya çözüm ortağının bunun için sunduğu özellikleri kendi belgesinden kontrol et.
- **Kayıt:** Sipariş sohbette kalmasın; e-ticaret altyapısına veya en azından bir sipariş tablosuna işle. Hangi siparişin WhatsApp'tan geldiğini ölçemezsen kanalın değerini bilemezsin (bağlantılarda UTM, sipariş kaydında kaynak alanı).
- **Pazaryeri müşterisi:** Pazaryerinden gelen müşteriyi WhatsApp'a çekmek pazaryerinin satıcı kurallarıyla sınırlanabilir; önce güncel kurallara bak.

---

## Mesaj biçimleri

| Biçim | Sınır | En iyi kullanım |
|---|---|---|
| **Yanıt düğmeleri** | En fazla 3 düğme, düğme başına 20 karakter | Evet/hayır, yol seçimi, ret |
| **Liste mesajı** | En fazla 10 bölüm ve toplam 10 satır, satır başlığı 24 karakter | Ürün kategorileri, randevu saatleri, ön eleme |
| **Bağlantı / arama düğmesi** (şablonlarda) | Bağlantı açar veya arama başlatır | Ödeme, kargo takibi, destek hattı |
| **Görsel başlık** | Görsel, video veya belge | Ürün görseli, fatura |
| **Katalog / ürün mesajı** | Meta ticaret kataloğundan çeker | Sohbet içinde göz atma ve satın alma |

Kaynaklar: https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/interactive-reply-buttons-messages , https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/interactive-list-messages (İngilizce).

Metin ilkeleri:

- Her baloncuk 1-3 kısa cümle.
- Çıplak bağlantı yapıştırmak yerine düğme kullan.
- WhatsApp biçimlendirmesi çalışır: `*kalın*`, `_italik_`, satır sonu.
- Bir iki emoji olabilir; SMS'tekinin aksine WhatsApp'ta emoji maliyeti değiştirmez. Türkçe karakter de sorun değildir.
- Şablonun ilk satırında markanı yaz; çoğu kişi numaranı rehberine kaydetmemiştir.
- Hitap bağlam dosyasındaki **Hitap** alanından: sen ya da siz, karıştırma.

---

## Akış örnekleri

### 1. Terk edilen sepet

- **Tetikleyici:** Terkten 45-60 dakika sonra, yalnız WhatsApp pazarlama izni olan kişiye
- **Tür:** Pazarlama şablonu
- **Çıkış:** Satın alma, ret veya 48 saat
- **İkinci temas** (isteğe bağlı, 24 saat sonra): İlki okunmadıysa veya tıklanmadıysa; indirim varsa burada

```text
Başlık: [ürün görseli]
Gövde: Merhaba {{1}}, [Marka]'dan yazıyoruz. Sepetinde {{2}} kaldı. Siparişini tamamlamak istersen aşağıdaki düğme seni doğrudan ödemeye götürür.
Alt bilgi: Kampanya almamak için "Kampanyaları durdur"a dokun.
Düğmeler: [Bağlantı: Siparişi tamamla] [Hızlı yanıt: Sorum var] [Hızlı yanıt: Kampanyaları durdur]
```

"Sorum var" müşteri hizmetleri penceresini açar; konuşmayı aşağıdaki temsilciye aktarma akışına yönlendir.

### 2. Hoş geldin (izin veya reklam sonrası)

- **Tetikleyici:** İzinden hemen sonra veya reklamdan gelen ilk mesaj
- **Tür:** Kişi az önce yazdıysa (pencere açık) serbest mesaj, değilse pazarlama şablonu

```text
Merhaba {{1}}, [Marka]'ya hoş geldin. İlk siparişine özel kodun: HOSGELDIN15. Bugün ne arıyorsun?
Düğmeler: [Cilt bakımı] [Saç bakımı] [Sadece bakıyorum]
```

Her düğme 2-3 ürün önerisine ve ödeme bağlantısına gider. Kişi reklamdan geldiyse pazarlama iznini burada iste.

### 3. Geri kazanım

- **Kitle:** 60-90 gündür alışveriş yapmayan, izinli müşteriler
- **Tür:** Pazarlama şablonu
- **Sıklık:** Bu kitleye ayda 1-2 pazarlama mesajı. Fazlası engelleme ve kişi başı sınır hatası getirir

```text
Merhaba {{1}}, [Marka]'dan yazıyoruz. Aldığın {{2}} genelde bu zamanlarda bitiyor. Senin için bir paket ayıralım mı?
Düğmeler: [Evet, sipariş ver] [Şimdi değil] [Kampanyaları durdur]
```

"Şimdi değil" 30 gün beklemeye alır; "Kampanyaları durdur" izni kaldırır.

### 4. Temsilciye aktarma

- **Tetikleyici:** Yardım düğmesi, "temsilci" gibi bir kelime veya botun iki kez anlamaması
- **Tür:** Servis mesajları (pencere açık). Ayda 1.000'i aşınca ücretli olduğu için sorunu az mesajla çöz

```text
Anladım, seni ekibimizden birine bağlıyorum. Hafta içi 09.00-18.00 arasında genellikle 10 dakika içinde yanıt veriyoruz.
```

Sepet veya sipariş bilgisini temsilciye aktar ki müşteri her şeyi baştan anlatmasın. Mesai dışında ne zaman dönüleceğini söyle ve sık sorulan sorular listesini öner. Yanıt 24 saati geçerse cevap için hizmet şablonu gerekir.

---

## Kaynaklar

Hepsi İngilizce; Kasım 2026'da kontrol edildi. Kullanmadan önce güncel hâline bak.

- Fiyatlandırma, müşteri hizmetleri penceresi ve ücretsiz giriş penceresi: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
- Şablon kategorileri: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-categorization
- İzin (opt-in): https://developers.facebook.com/documentation/business-messaging/whatsapp/getting-opt-in
- Mesaj limitleri: https://developers.facebook.com/documentation/business-messaging/whatsapp/messaging-limits
- Kişi başına pazarlama sınırı: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/marketing-templates/per-user-limits/
- Yanıt düğmeleri: https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/interactive-reply-buttons-messages
- Liste mesajları: https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/interactive-list-messages
- WhatsApp Business uygulaması: https://whatsappbusiness.com/products/business-app/
