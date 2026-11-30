# İlk Kullanım Deney Fikirleri

İlk kullanım ve aktivasyon için A/B testi ve deney fikirlerinin kapsamlı listesi. Kazananı yalnız kurulumu tamamlama oranına göre seçme; sonraki elde tutmaya ve müşteriye dönüşüme de bak. Test tasarımı ve örneklem büyüklüğü için `pazarlama:ab-testi` (henüz yayımlanmadıysa orijinal paketteki `ab-testing`).

## İçindekiler
- Akışı sadeleştirme deneyleri (sürtünmeyi azaltma, adım sırası, ilerleme ve motivasyon)
- Yönlendirmeli deneyim deneyleri (ürün turları, eylem çağrıları, arayüz rehberliği)
- Kişiselleştirme deneyleri (segmentlere ayırma, dinamik içerik)
- Hızlı kazanım ve etkileşim deneyleri (değere ulaşma süresi, motivasyon mekanikleri, destek ve yardım)
- E-posta ve çok kanallı deneyler (ilk kullanım e-postaları, e-posta içeriği, geri bildirim)
- Geri kazanma deneyleri (takılan kullanıcılar, geri dönüş deneyimi)
- Teknik ve kullanıcı deneyimi deneyleri (performans, mobil, erişilebilirlik)
- İzlenecek ölçütler

## Akışı sadeleştirme deneyleri

### Sürtünmeyi azaltma

| Test | Hipotez |
|---|---|
| E-posta / telefon doğrulamasının zamanı | İlk kullanım sırasında mı, sonrasında mı |
| Boş ekran mı, örnek veri mi | Önceden doldurulmuş örnekler |
| Hazır şablonlar | Şablonla kurulumu hızlandırmak |
| Google / Apple ile giriş | Hesap bağlamayı hızlandırmak |
| Zorunlu adım sayısı | Daha az zorunlu adım |
| İsteğe bağlı ve zorunlu alanlar | Zorunluları en aza indirmek |
| Atlama seçenekleri | Kritik olmayan adımların geçilebilmesi |
| Uzun resmî adımın yeri | e-Fatura, API anahtarı gibi adımları ilk oturumdan sonraya atmak |

### Adım sırası

| Test | Hipotez |
|---|---|
| Adım sıralaması | Farklı sıraları denemek |
| Önce değer sıralaması | En değerli özellik önce |
| Sürtünmenin yeri | Zor adımları sona almak |
| Zorunlu-isteğe bağlı dengesi | Zorunlu adımların oranı |
| Tek yol mu, dallanan yol mu | Tek yol ile kişiselleştirilmiş yol |
| Hızlı başlangıç mı, tam kurulum mu | Değere giden en kısa yol |

### İlerleme ve motivasyon

| Test | Hipotez |
|---|---|
| İlerleme çubukları | Tamamlanma yüzdesini göstermek |
| Kontrol listesi uzunluğu | 3-5 madde ile 5-7 madde |
| Oyunlaştırma | Rozet, ödül, başarı |
| Tamamlanma mesajı | "%X tamamlandı" görünürlüğü |
| Başlangıç noktası | %20'den başlamak ile %0'dan başlamak |
| Kutlama anları | Tamamlananları görünür kılmak |

---

## Yönlendirmeli deneyim deneyleri

### Ürün turları

| Test | Hipotez |
|---|---|
| Etkileşimli turlar | Navattic, Storylane gibi araçlarla |
| İpucu mu, açılır pencere mi | Göze batmayan ile dikkat çeken rehberlik |
| Video anlatımlar | Karmaşık iş akışları için |
| Kendi hızında mı, yönlendirmeli mi | Kullanıcı kontrolü ile yapılandırılmış yol |
| Tur uzunluğu | Kısa ile kapsamlı |
| Turun başlaması | Otomatik ile kullanıcının başlatması |

### Eylem çağrıları (CTA)

| Test | Hipotez |
|---|---|
| Düğme metni | Eyleme dönük metinler ("İlk faturanı oluştur" ile "Devam") |
| Düğmenin yeri | Ekrandaki konumu |
| Uygulama içi ipuçları | Özellik keşfi hatırlatmaları |
| Sabit eylem çağrısı | İlk kullanım boyunca ekranda kalması |
| Düğme kontrastı | Görsel belirginlik |
| İkincil eylem çağrısı | "Daha fazla bilgi" ile yalnız ana düğme |

### Arayüz rehberliği

| Test | Hipotez |
|---|---|
| Vurgu noktaları | Önemli özelliklere dikkat çekmek |
| Bağlam içi ipucu kartları | Yerinde ipuçları |
| Yeni özellik duyuruları | Yeni özelliğin keşfi |
| Bağlam içi yardım | Kullanıcının ihtiyaç duyduğu yerde yardım |
| Arama mı, yönlendirme mi | Kendi kendine bulma ile yönlendirilme |

---

## Kişiselleştirme deneyleri

### Segmentlere ayırma

| Test | Hipotez |
|---|---|
| Role göre ilk kullanım | Role göre farklı yollar |
| Hedefe göre yollar | Belirtilen hedefe göre özelleştirme |
| Role özel paneller | İlgili varsayılan görünümler |
| Kullanım amacı sorusu | Cevaba göre kişiselleştirme |
| Sektöre özel yollar | Dikey özelleştirme (ör. e-ticaret satıcısı, muhasebe bürosu, klinik) |
| Deneyime göre | Yeni başlayan ile uzman yolları |

Kişiselleştirme için sorduğun her soru kişisel veri olabilir; aydınlatma ve açık rıza ayrımı için `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`. Hukuki tavsiye değildir.

### Dinamik içerik

| Test | Hipotez |
|---|---|
| Kişisel karşılama | Ad, şirket, rol |
| Sektör örnekleri | İlgili kullanım örnekleri |
| Dinamik öneriler | Kullanıcının cevaplarına göre |
| Şablon önerileri | Segmente göre doldurulmuş |
| Özellik vurgusu | Belirtilen hedefle ilgili olanlar |
| Kıyas verileri | Sektöre özel ölçütler |

---

## Hızlı kazanım ve etkileşim deneyleri

### Değere ulaşma süresi

| Test | Hipotez |
|---|---|
| İlk hızlı kazanım | "İlk X'ini tamamla" |
| Başarı mesajları | Önemli eylemlerden sonra |
| İlerleme kutlamaları | Dönüm noktaları |
| Sonraki adım önerileri | Her tamamlamadan sonra |
| Değeri gösterme | Kullanıcının ne başardığını göstermek |
| Sonucun önizlemesi | Başarının neye benzediği |

### Motivasyon mekanikleri

| Test | Hipotez |
|---|---|
| Başarı rozetleri | Oyunlaştırma öğeleri |
| Seriler | Art arda günlerde kullanım |
| Sıralama tabloları | Sosyal karşılaştırma (uygunsa) |
| Ödüller | Tamamlama teşvikleri |
| Kilit açma mekaniği | Özelliklerin kademeli açılması |

Ödül olarak indirim, hediye veya çekiliş kullanacaksan kurgunun kurallarını ve iletişimini önceden kontrol et: `pazarlama:pazarlama-mevzuati` → `references/cekilis-ve-kampanya.md`. Hukuki tavsiye değildir.

### Destek ve yardım

| Test | Hipotez |
|---|---|
| Ücretsiz kurulum görüşmesi | Karmaşık ürünler için |
| Bağlam içi yardım | İlk kullanım boyunca |
| Canlı destek veya WhatsApp hattı | İlk kullanım sırasında ulaşılabilirlik |
| Proaktif temas | Takılan kullanıcılar için |
| Kendi kendine yardım kaynakları | Yardım belgeleri, videolar |
| Topluluk erişimi | Erken aşamada akran desteği |

---

## E-posta ve çok kanallı deneyler

### İlk kullanım e-postaları

| Test | Hipotez |
|---|---|
| Kurucudan hoş geldin e-postası | Kişisel ile genel |
| Davranışa bağlı tetikleyiciler | Eyleme / eylemsizliğe göre |
| E-posta zamanı | Hemen ile gecikmeli |
| E-posta sıklığı | Daha çok ile daha az temas |
| Kısa ipucu biçimi | Kısa ve uygulanabilir içerik |
| E-postada video | Daha ilgi çekici biçim |

E-postaya indirim veya yükseltme teklifi koymak, bilgilendirme iletisini ticari iletiye çevirir; bu durumda önceden onay ve İYS kontrolü gerekir (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`; hukuki tavsiye değildir). Dizinin yazımı için `pazarlama:eposta-akislari` (henüz yayımlanmadıysa orijinal paketteki `emails`).

### E-posta içeriği

| Test | Hipotez |
|---|---|
| Konu satırları | Açılma oranı |
| Kişiselleştirme derinliği | Ad ile davranışa dayalı |
| Eylem çağrısının belirginliği | Tek ve net eylem |
| Sosyal kanıt | E-postada kullanıcı yorumları |
| Süre hatırlatması | Deneme bitiş hatırlatmaları (gerçek bitiş tarihiyle) |
| Düz metin mi, tasarımlı mı | Biçim testi |
| Hitap | Sen ile siz (yalnız marka sesi henüz kararlaştırılmadıysa; karar verildiyse bütün kanallarda aynı hitap) |

### Geri bildirim döngüleri

| Test | Hipotez |
|---|---|
| İlk kullanımda NPS | Ne zaman sorulmalı |
| Engel sorusu | "Seni ne durduruyor?" / "Sizi ne durduruyor?" |
| NPS sonrası takip | Puana göre eylem |
| Uygulama içi geri bildirim | Özelliklerde beğen / beğenme |
| Anket zamanı | Geri bildirimin ne zaman isteneceği |
| Geri bildirim teşviki | Tamamlayana ödül |

---

## Geri kazanma deneyleri

### Takılan kullanıcılar

| Test | Hipotez |
|---|---|
| Geri kazanma e-postasının zamanı | Ne zaman gönderilmeli |
| Kişisel temas | İnsan ile otomatik |
| Sadeleştirilmiş yol | Geri dönenler için daha az adım |
| Teşvik teklifleri | İndirim veya uzatılmış deneme (teklif içeren ileti ticari iletidir) |
| Sorunu bulma | Neyin engel olduğunu sormak |
| Demo teklifi | Canlı tanıtım |

### Geri dönüş deneyimi

| Test | Hipotez |
|---|---|
| Tekrar hoş geldin mesajı | Geri dönüşü fark etmek |
| Kaldığı yerden devam | İlerlemeyi geri getirmek |
| Değişenler | Yokken neler oldu |
| Yeniden ilk kullanım | Baştan başlama seçeneği |
| Süre hatırlatması | Denemede kalan süre |

---

## Teknik ve kullanıcı deneyimi deneyleri

### Performans

| Test | Hipotez |
|---|---|
| Yükleme süresini kısaltma | Daha hızlı = daha yüksek tamamlama |
| Kademeli yükleme | Algılanan performans |
| Çevrimdışı çalışma | Mobil deneyim |
| Hata yönetimi | Hatadan zarifçe kurtulma, girilen bilginin korunması |

### Mobil ilk kullanım

| Test | Hipotez |
|---|---|
| Dokunma alanları | Boyut ve aralık |
| Kaydırarak gezinme | Mobile özgü kalıplar |
| Ekran sayısı | Daha az ekran |
| Giriş alanlarını iyileştirme | Mobil uyumlu formlar (doğru klavye tipi, otomatik doldurma) |
| İzin zamanı | Ne zaman sorulmalı; ön izin ekranı var mı yok mu |

### Erişilebilirlik

| Test | Hipotez |
|---|---|
| Ekran okuyucu desteği | Erişilebilirliğin etkisi |
| Klavyeyle gezinme | Fare kullanmayanlar |
| Renk kontrastı | Görünürlük |
| Yazı boyutu | Okunabilirlik |

---

## İzlenecek ölçütler

Bütün deneylerde şunları ölç:

| Ölçüt | Açıklama |
|---|---|
| Aktivasyon oranı | Aktivasyon olayına ulaşanların oranı |
| Aktivasyona kadar geçen süre | İlk değere kadar geçen saat / gün |
| Adım tamamlama oranı | Her adımı tamamlayanların oranı |
| Terk noktaları | Kullanıcıların bıraktığı yerler |
| Geri dönüş oranı | Geri gelen kullanıcılar |
| 1./7./30. gün elde tutma | Zaman içindeki kullanım |
| Özellik benimseme | Hangi özelliklerin kullanıldığı |
| Destek talepleri | İlk kullanım sırasındaki talep sayısı (WhatsApp ve telefon dahil) |
