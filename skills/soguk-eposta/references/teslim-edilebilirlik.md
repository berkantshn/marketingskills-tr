# Soğuk E-postada Teslim Edilebilirlik

En iyi soğuk e-posta da spam klasörüne düşerse hiçbir işe yaramaz. Teslim edilebilirlik (deliverability: e-postanın gelen kutusuna ulaşabilmesi) ilk gönderimden önce kurulur, sonra her hafta izlenir. Bu dosya gönderim altyapısını, posta sağlayıcılarının kurallarını, hacim sınırlarını, ısındırmayı, izlemeyi ve ne zaman durulacağını anlatır.

İçindekiler: sağlayıcı kuralları · gönderim altyapısı · ısındırma · e-postanın kendisi · göndermeden önce doğrula · izleme · zarar durdurma kuralları · sık hatalar · araçlar

Sağlayıcı kuralları resmî belgelerinden alındı (adresleri satır içinde, İngilizce). Hacim ve oran önerilerinin çoğu ise orijinal pakete göre gönderim altyapısı satan şirketlerin verisidir. Posta sağlayıcıları uygulamayı haber vermeden değiştirir; hacim rakamlarını başlangıç noktası say, kararı kendi yerleşim testlerine bırak.

Teknik kurallar hukuki yükümlülüklerin yerine geçmez: İYS kaydı, ret kontrolü ve iletideki zorunlu bilgiler için [ticari-ileti-ve-kvkk.md](ticari-ileti-ve-kvkk.md).

## Google, Yahoo ve Microsoft'un kuralları

| Sağlayıcı | Ne istiyor | Kaynak |
|---|---|---|
| **Gmail** (kişisel @gmail.com ve @googlemail.com hesapları) | Herkes için: SPF veya DKIM, geçerli ileri ve ters DNS (PTR) kaydı, TLS bağlantısı, Postmaster Tools'ta spam oranının %0,3'ün altında olması. Toplu göndericiler (24 saatte kişisel Gmail hesaplarına 5.000'e yakın veya daha fazla ileti) için ayrıca SPF ve DKIM'in ikisi, en az `p=none` olan DMARC, "Kimden" alanının SPF veya DKIM alan adıyla hizalanması, pazarlama ve abonelik iletilerinde tek tıkla abonelikten çıkma ve gövdede görünür bir çıkma bağlantısı | https://support.google.com/a/answer/81126 |
| **Yahoo** | Herkes için: SPF veya DKIM, geçerli ileri ve ters DNS, spam oranı %0,3'ün altında. Toplu göndericiler için ayrıca SPF ve DKIM'in ikisi, `p=none` veya daha sıkı DMARC (geçmeli), hizalama, tek tıkla çıkma ve gövdede görünür çıkma bağlantısı, çıkma taleplerinin 2 gün içinde uygulanması | https://senders.yahooinc.com/best-practices/ |
| **Microsoft** (Outlook.com, Hotmail, Live) | Günde 5.000'den fazla gönderen alan adları için SPF ve DKIM'in geçmesi, en az `p=none` olan ve SPF veya DKIM ile hizalanan DMARC | https://techcommunity.microsoft.com/blog/microsoftdefenderforoffice365blog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730 |

Belgelerden önemli ayrıntılar:

- **Google:** Toplu gönderici olarak sınıflandırılan gönderici kalıcı olarak öyle sayılır. Hacim ana alan adı düzeyinde sayılır (bir alt alan adından gönderilenler ana alan adına eklenir). Kurallar Google Workspace hesaplarına giden iletilere uygulanmaz, kişisel Gmail hesaplarına gidenlere uygulanır. Google, uymayan iletilerin Kasım 2025'ten itibaren geçici ve kalıcı retler dâhil aksamalar yaşayacağını duyurdu. İşlem iletileri (şifre sıfırlama, rezervasyon onayı) tek tıkla çıkma şartının dışındadır. Kaynak: https://support.google.com/a/answer/14229414
- **Google spam oranı:** Belge oranı %0,1'in altında tutmayı ve hiçbir zaman %0,3'e ulaşmamayı öneriyor (https://support.google.com/a/answer/81126).
- **Yahoo:** DMARC raporları için `rua` etiketi şiddetle önerilir; pazarlama postasını kullanıcı ve işlem postasından farklı IP ve DKIM alan adlarından göndermek önerilir; liste satın almamak ve geçersiz alıcıları hemen çıkarmak liste sağlığı önerileri arasındadır.
- **Microsoft:** Duyuruya göre uymayan iletiler 5 Mayıs 2025'ten sonra önce Gereksiz (Junk) klasörüne yönlendirilecek, ret daha sonra uygulanacaktı; ret hata kodu `550; 5.7.515`. Duyuru metni bu konuda kendi içinde tutarsız (bir yerde 5 Mayıs'tan itibaren ret deniyor); güncel durumu sayfadan kontrol et. Microsoft ayrıca görünür çıkma bağlantısı, liste temizliği ve alıcıların onay vermiş olmasını öneriyor.

Günde birkaç yüz e-posta gönderen bir soğuk erişim programı teknik olarak "toplu gönderici" sayılmaz. Kurallara yine uy: her filtrenin neyi ödüllendirdiğini anlatırlar ve şikâyet eşiği herkese uygulanır. Türkiye'de B2B alıcıların önemli bir kısmı Google Workspace veya Microsoft 365 kullanır; bu kurumsal hesapların kendi filtreleri vardır ve kişisel hesap kurallarının dışında kalmaları daha gevşek oldukları anlamına gelmez.

**Şikâyet oranı:** %0,1'in altında tut, %0,3'e asla ulaşma. Orijinal pakete göre uygulayıcılar Workspace gönderiminin %0,3'ten çok önce bozulduğunu bildiriyor.

## Gönderim altyapısı

**Soğuk e-postayı ana alan adından gönderme.** Tek bir kötü kampanya, müşterilerinin, faturalarının ve şifre sıfırlama e-postalarının bağlı olduğu alan adına zarar verebilir.

1. **Açıkça sana ait olduğu anlaşılan ikinci alan adları al** (ana alan adın `example.com` ise `examplehq.com`, `getexample.com` gibi). Her birini ana siteye yönlendir. Ayrı alan adı itibarı korumak içindir: imzadaki ticaret unvanı, MERSİS numarası ve web adresi alıcının seni tanımasını sağlamalı. Alıcıdan kimliğini gizleyen veya şikâyetten kaçmak için sürekli alan adı değiştiren bir düzen kurma.
2. **Her alan adını doğrula:** SPF, DKIM ve DMARC (başlangıçta rapor toplayan `p=none`), "Kimden" alan adıyla hizalı. Özel izleme alan adını yalnız tıklama izliyorsan ekle (aşağıda "Takip").
3. **Alan adı başına 2-3 posta kutusu aç;** her biri ekipteki gerçek bir kişiye ait olsun, adı ve imzası gerçek olsun. Var olmayan kişiler adına kutu açma (neden: [abd-taktikleri-turkiye-riskleri.md](abd-taktikleri-turkiye-riskleri.md)). Orijinal pakete göre tek bir posta kutusunun takma adlarını (alias) çoğaltmak Google ve Microsoft'ta kullanım koşullarının kötüye kullanımı sayılır.
4. **Posta kutularını yalnız düzgün lisanslı kaynaklardan al.** Orijinal pakete göre Google 2025 sonunda eğitim, sivil toplum veya eski hesaplar üzerine kurulmuş, yeniden satılan çok sayıda Workspace posta kutusunu askıya aldı. Ucuz "bayi" kutuları en iyi ihtimalle tek kullanımlıktır.
5. **Mümkünse sağlayıcıyı alıcılarına uydur.** Google Workspace kullanan kitleler (çoğu girişim ve SaaS şirketi) için Google'da, Microsoft 365 kullanan kurumsal kitleler için Microsoft'ta barındırılan kutular. Orijinal pakete göre ikisi eşleştiğinde gelen kutusuna düşme oranı artıyor. Alıcının posta sağlayıcısını MX kaydından görebilirsin.

### Hacim hesabı

Orijinal pakete göre başlangıç değerleri:

| Ayar | Başlangıç noktası |
|---|---|
| Posta kutusu başına günlük gönderim | 20-30 (Google'da barındırılan); Microsoft'ta daha düşükle başla, uygulayıcı raporları tek hanelilerden onlarcaya kadar değişiyor |
| Alan adı başına posta kutusu | 2-3 |
| Günlük hacim | Posta kutusu × kutu başına gönderim |

Örnek: günde 500 gönderim ≈ kutu başına 25'ten 20 posta kutusu ≈ 7-10 alan adı. Takip e-postaları günlük hacme dâhildir.

Yedek planla. Yanan bir alan adını programı durdurmadan değiştirebilmek için alan adlarının yaklaşık %10-20'si kadar fazlasını ısınmış ve boşta tut.

Türkiye'de B2B hedef kitleler çoğu zaman dardır (bir ildeki belirli bir sektör, belirli büyüklükteki şirketler). Hacmi büyütmeden önce listenin gerçekten o kadar büyük olup olmadığına bak; aynı şirkete farklı kutulardan yazmak hem ret hem itibar riski taşır.

## Isındırma

Yeni posta kutuları tam soğuk hacme geçmeden önce birkaç haftalık bir artış dönemine ihtiyaç duyar. Orijinal pakete göre:

- **1-2. hafta:** yalnız ısındırma ve cevap vermesi muhtemel kişilere birkaç gerçek e-posta
- **3-4. hafta:** kutu başına günde 5-10 soğuk gönderimle başla, yavaş yavaş artır
- **Sonrası:** arka planda hafif ısındırma devam etsin

Isındırma ağları yeni kutulara hâlâ yardım eder, ama tek etkileşimi ısındırma trafiği olan bir kutu tanınabilir bir desendir. En güçlü itibar sinyali gerçek cevaplardır; insanların cevap verdiği e-postalar yazmanın bir nedeni daha.

## E-postanın kendisi

- **Düz metin.** Görsel, HTML şablon, ek yok.
- **İlk e-postada bağlantı yok,** sonrakilerde en fazla bir bağlantı. Bağlantı kısaltıcı kullanma.
- **Açılma takibini kapat.** Apple Mail Gizlilik Koruması açılma verisini anlamsızlaştırır, takip pikseli de spam sinyalidir. Orijinal pakete göre büyük bir gönderici veri kümesinde açılma takibi kapatılınca cevap oranı yaklaşık iki katına çıktı. Cevapları ölç.
- **Tıklama takibini** gerekmedikçe kapat; gerekiyorsa yalnız özel izleme alan adıyla kullan.
- **İlk e-posta kısa olsun.** Orijinal paket yaklaşık 80 İngilizce kelimenin altını önerir; Türkçe eklemeli olduğu için aynı içerik daha az kelimeyle yazılır, 50-70 kelimeyi üst sınır say.
- **Metni çeşitlendir.** Binlerce gönderimde aynı gövde toplu posta gibi görünür. Segmente özel metin ve gerçek kişiselleştirme bunu doğal olarak çözer. Kelime döndürmeyi (spintax) son çare olarak tut; Türkçede ekler yüzünden döndürülmüş cümleler kolayca bozulur.
- **Kimlik ve ret satırı.** İmzada ticaret unvanı, MERSİS numarası ve iletişim bilgisi; düz metin bir ret satırı ("Bu konu sizin için uygun değilse 'hayır' yazmanız yeterli, bir daha yazmam.") ve yanında yalnız ret için ayrılmış tek tıklık bir çıkış bağlantısı (cevapla ret tek başına yeterli mi, netleşmedi). Örnekler: [turkce-sablonlar.md](turkce-sablonlar.md). Mevzuat: [ticari-ileti-ve-kvkk.md](ticari-ileti-ve-kvkk.md).

## Göndermeden önce doğrula

Geri dönen e-posta, bir alan adına zarar vermenin en hızlı yoludur. Orijinal pakete göre kampanya başına %2'nin altında tut; %1'in altı en iyiler arasındadır. Birkaç yüzdelik geri dönüş görülen tek bir gün Google'da incelemeyi tetikleyebilir.

- Her listeyi yüklemeden önce doğrula; yaklaşık bir haftadan eski her şeyi yeniden doğrula.
- Her adresi kabul eden (catch-all) alan adları için bir kural belirle; ayrıntı `pazarlama:musteri-adayi-bulma` skill'inin kaynak bulma ve zenginleştirme referansında.
- Geri dönüş oranı %2'yi geçen kampanyayı otomatik durdur.
- Doğrulama araçlarına liste yüklemek de kişisel veri işleme ve çoğu zaman yurt dışına aktarımdır ([ticari-ileti-ve-kvkk.md](ticari-ileti-ve-kvkk.md)).

## İzleme

| Kontrol | Nasıl | Ne zaman |
|---|---|---|
| Gelen kutusuna düşme | Tohum testleri (MailReach, GlockApps veya gönderim aracının kendi testi) | Her yeni kampanyadan önce ve haftalık |
| Alan adı itibarı | Google Postmaster Tools (https://gmail.com/postmaster); Microsoft SNDS | Haftalık |
| Geri dönüş oranı | Gönderim aracı, kampanya ve kutu bazında | Günlük |
| Spam şikâyetleri | Postmaster Tools; içinde "spam", "istemiyorum", "çıkarın" geçen cevaplar | Haftalık |
| Kara listeler | Her gönderim alan adı için bir kara liste kontrol aracı | Haftalık |
| Kimlik doğrulama | DMARC toplu raporları | Aylık |
| Ret ve İYS | Gelen retlerin bütün kanallarda durdurulduğu ve İYS'ye bildirildiği | Her ret geldiğinde, haftalık kontrol |

## Zarar durdurma kuralları

Bunları başlamadan önce belirle ve aracın izin verdiği yerde otomatik uygula. Eşikler orijinal pakete göredir:

| Tetikleyici | Eylem |
|---|---|
| Bir kampanyada geri dönüş %2'nin üzerinde | Kampanyayı durdur, listeyi yeniden doğrula |
| Bir kutu veya alan adında gelen kutusuna düşme ~%70'in altında | Rotasyondan çıkar, ısındırmaya döndür, nedenini araştır |
| Spam şikâyeti %0,1'e yaklaşıyor | Durdur, hacmi düşür, hedeflemeyi ve metni gözden geçir |
| Alan adı büyük bir kara listede | O alan adından göndermeyi kes; listeden çıkarılmasını iste veya emekliye ayır |
| 300'den fazla gönderimden sonra cevap oranı ~%1'in altında | Kampanyayı durdur; hedefleme veya teklif yanlış, hacmi artırmak durumu kötüleştirir |
| Aynı hafta içinde birden çok "adresimi nereden buldunuz" veya şikâyet | Durdur; listenin kaynağını ve tacir/esnaf kontrolünü gözden geçir |

## Sık hatalar

- Ana alan adından göndermek
- En ucuz bayi posta kutularını alıp hepsini birden kaybetmek
- "Veri sağlayıcı zaten doğruladı" diye doğrulamayı atlamak
- Açılma takibini açık bırakıp gerçek olmayan bir sayıyı iyileştirmeye çalışmak
- Düşük cevap oranını hacmi artırarak düzeltmeye çalışmak
- İlk günden ısındırma ve soğuk gönderimi tam hacimle yapmak
- İYS kaydını ve ret kontrolünü teknik kurulumdan sonraya bırakmak

## Araçlar

Orijinal pakete göre (hepsi yabancı araçlar; belgeleri İngilizce):

| İş | Seçenekler |
|---|---|
| Gönderim ve posta kutusu rotasyonu | Instantly, Smartlead, lemlist, EmailBison, Salesforge |
| Alan adı ve posta kutusu kurulumu | Inframail, Maildoso, Mailforge, Truelist Outbound, Zapmail veya doğrudan Google Workspace ve Microsoft 365 |
| Yerleşim testi | GlockApps, MailReach veya gönderim aracının kendi testi |
| İtibar | Google Postmaster Tools, Microsoft SNDS |
| DMARC izleme | EasyDMARC, dmarcian, Valimail |
| Liste doğrulama | Bouncer, MillionVerifier, NeverBounce, Truelist, ZeroBounce ve diğerleri |

Kurulum rehberleri: orijinal paketin [araç listesi](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md) (İngilizce). Truelist, orijinal paketin bakımını yapan kişinin ürünüdür; önerirsen bunu belirt.
