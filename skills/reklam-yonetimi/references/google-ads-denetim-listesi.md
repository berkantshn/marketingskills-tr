# Google Ads Denetim Listesi (E-ticaret)

Canlı bir Google Ads + Merchant Center hesabının e-ticaret odaklı, madde madde denetimi: 11 kategoride 32 kontrol. Amaç boşa giden harcamayı bulmak, yeni müşteri fırsatlarını ortaya çıkarmak ve ölçeklemeden önce ek geliri görünür kılmak.

**Önce [denetim-korkuluklari.md](denetim-korkuluklari.md) dosyasını yükle; her maddenin nasıl puanlanacağını o belirler.** Kısası: her kontrol tam olarak şu dört sonuçtan birine bağlanır: **geçti / kaldı / bilinmiyor / uygulanamaz.** *Bilinmiyor* (kanıt yok) kapsamı düşürür, sağlığı asla düşürmez. *Uygulanamaz* (örneğin lead toplayan bir hesapta Alışveriş kontrolleri) ikisini de etkilemez. Göremediğin şeyi puanlama, negatif anahtar kelime uydurma ve canlı hesaba dokunmadan önce her değişikliği taslak olarak hazırla.

Yukarıdan aşağı çalış. Her madde için sonucu, gördüğün kanıtı (veya eksik kaynağı) ve kaldıysa uygulanmış değil, **taslak** bir düzeltmeyi kaydet.

---

## Takip

1. **Dönüşüm takibi yapılandırması:** Satın almalar için tek bir doğru kaynak olduğunu doğrula. Aynı siparişi sayan iki sistem (GA4 içe aktarımı + yerel etiket ya da çift gtag) dönüşümleri şişirir ve teklif sistemini hayalî hacme göre optimize ettirir. Türkiye'de satın alma yalnız ödeme kuruluşunun (PayTR, iyzico vb.) onayından sonra sayılmalı; 3D Secure dönüşü ve teşekkür sayfasının yeniden yüklenmesi çift sayımın en sık kaynaklarıdır. *Çift sayım varsa veya satın alma değeri eksikse kaldı; doğru değer ve `TRY` para birimiyle doğrulanmış bir test dönüşümü varsa geçti.* Derinlemesine: `pazarlama:donusum-takibi`.

## Hedefleme

2. **Kitle hedeflemesi için müşteri listesi:** Müşteri listesinin (Customer Match) yüklendiğini ve *gerçekten kullanıldığını* kontrol et: yeni müşteri kampanyalarında sinyal kaynağı olarak, gereken yerde (ek satış amacı olmayan kampanyalarda mevcut alıcılar) hariç tutma olarak. Yüklenmiş ama kullanılmıyorsa kaldı. Listeyi yüklemenin KVKK boyutu (aydınlatma, açık rıza, yurt dışı aktarım) için `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; hukuki tavsiye değildir. Derinlemesine: [kitle-hedefleme.md](kitle-hedefleme.md).
3. **Negatif anahtar kelime listeleri** *(Arama, Alışveriş)*: Paylaşılan ve kampanya düzeyindeki negatifleri alakasız, pazar dışı veya kârsız sorgular açısından incele. **Arama terimleri raporu yoksa bilinmiyor, kaldı değil.** Hayal gücünden negatif aday sayma; raporu iste ve aşırı engelleme incelemesini yap ([denetim-korkuluklari.md](denetim-korkuluklari.md)). Türkçe ekler ve karaktersiz yazım için [google-arama-rehberi.md](google-arama-rehberi.md).

## Kampanya yapısı

4. **Marka ve marka dışı ayrımı:** Marka trafiğini kendi kampanyasına ayır. "Genel" veya her şeyi toplayan kampanyalara gömülü marka terimleri karma ROAS'ı şişirir ve marka dışı verimsizliği gizler. Marka ve marka dışı aynı kampanyadaysa ve ayrı okunamıyorsa kaldı.

## Merchant Center

5. **Kargo ayarları:** Tanımlı teslim süreleri ve kargo ücretlerinin gerçek gönderimle uyuştuğunu doğrula. Hızı az göstermek açık artırmayı kaybettirir, fazla göstermek onaylanmama riski taşır. Ücretsiz kargo eşiği yansıtılmalı.
6. **Promosyonlar:** Süren indirim ve kampanyaların Merchant Center promosyonu olarak tanımlanıp ürün reklamlarında görünüp görünmediğine bak. Promosyonların Türkiye'de kullanılabilirliğini Merchant Center'ın güncel yardım sayfasından kontrol et. İndirim ve "önceki fiyat" gösterimi Türkiye'de ayrıca kurala bağlı: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` (hukuki tavsiye değildir).
7. **Ürün feed'i başlıkları:** Başlığın ilk ~70 karakteri hem sıralamayı hem tıklamayı yapar (orijinal pakete göre). En yüksek niyetli kelimenin, ardından temel özelliğin kesilmeden *önce* geldiğini doğrula; marka aranmıyorsa markayla başlayan başlıklar bu alanı harcar. Türkçe başlıkta alıcının yazdığı kelimeyi kullan ("bot" mu "çizme" mi), karaktersiz aramalar için ayrıca bir şey yapman gerekmez ama başlığı Türkçe karakterlerle doğru yaz.
8. **Ürün görselleri:** Görsellerin ürün listelerinde öne çıkıp çıkmadığını değerlendir (temiz, gerektiği yerde beyaz zemin, ama rakiplerden ayırt edilebilir). Zayıf görsel, teklif ne olursa olsun tıklama oranını sınırlar.
9. **Mağaza kalitesine genel bakış:** Merchant Center teşhislerini oku: onaylanmayan ürünler, eksik veya geçersiz özellikler (GTIN/barkod, stok durumu, fiyat uyuşmazlığı), feed uyarıları. Onaylanmamış ürün, sessizce sıfır gösterim alan gelirdir. Merchant Center fiyatın açılış sayfası ve ödeme sayfasındakiyle aynı tutar ve para biriminde olmasını ister ([fiyat özelliği](https://support.google.com/merchants/answer/6324371), İngilizce); Türkiye'de tüketiciye gösterilen fiyat KDV dâhildir (`pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md`), feed'deki fiyat da sayfadaki KDV dâhil fiyatla aynı olmalı. Taksitli fiyat gösteriyorsan peşin fiyatla karışmasın. Ürün yapısal verisi: `pazarlama:yapisal-veri`.
10. **Ürün puanları:** Ürün puanlarının yorum kaynağından aktarılıp yıldız olarak göründüğünü doğrula. Programın Türkiye'deki kullanılabilirliğini Merchant Center'dan kontrol et; yapılandırılmış ama yıldız göstermeyen bir feed peşine düşülecek bir kaldıdır. Yorumları toplarken ve gösterirken Türkiye'deki tüketici yorumu kuralları: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`.
11. **Uygun ürünlerde gösterim:** Bütün kataloğun gerçekten gösterildiğini, tüm gösterimleri birkaç yıldız ürünün emmediğini kontrol et. Sıfır gösterimli uygun ürünler test edilmemiş stoktur.

## Alışveriş ve ürün reklamları

> **Türkiye notu:** Google, Alışveriş reklamlarını 10 Ağustos 2020'den itibaren Türkiye'deki Google Arama sayfalarından kaldırdığını duyurdu ([Google Türkiye blogu](https://blog.google/intl/tr-tr/sirket-haberleri/googledan-haberler/2020_07_google-alisveris-reklamlari-ile-ilgili29)); Merchant Center ise Türkiye'yi Türk lirasıyla desteklenen ülkeler arasında gösteriyor ([desteklenen ülkeler](https://support.google.com/merchants/answer/160637), İngilizce). Bu bölümdeki maddeleri puanlamadan önce ürün reklamlarının hesabında hangi yüzeylerde (Alışveriş sekmesi, PMax kanalları, Demand Gen, dinamik yeniden pazarlama) gösterim aldığını yerleşim ve kanal raporlarından doğrula. Göremiyorsan madde **bilinmiyor**dur.

12. **Kampanya bölümlemesi:** Her Alışveriş/PMax bölümünün teklif sisteminin öğrenmesine yetecek dönüşüm hacmine (orijinal pakete göre ayda ~30-50+) sahip olduğunu doğrula. Aşırı bölümleme her kovayı aç bırakır; yapı eklemeden önce birleştir.
13. **Ürünler arasında bütçe dağılımı:** Harcamanın kâr bırakan ürünlere akıp akmadığını izle. Kaybedenler bütçeyi yerken kazananlar sınırlanıyorsa bu bir yeniden dağıtım kaldısıdır (kaydırmayı taslak olarak hazırla; öğrenmedeki bir kampanyayı refleksle yeniden yapılandırma). Kârı ölçerken komisyonu, kargoyu, taksit komisyonunu ve iadeyi düş.

## Teklif ve bütçe

14. **Teklif stratejisi: marka** *(Arama)*: Markada yüksek niyetli tıklamalar ucuz ve neredeyse kesindir; basit hedef ROAS veya Dönüşüm Değerini Artır, zaten kazanacağın hacim için Google'ın fazla ödemesine yol açabilir. Markada manuel veya portföy kontrolünü ya da sıkı bir hedefi tercih et.
15. **Kampanya teklif hedefleri:** Her hedef ROAS/EBM'yi kampanya türüne göre (marka/marka dışı, yıldız ürün/uzun kuyruk) kontrol et. Uyumsuz ekonomilere tek bir genel hedef uygulamak kaldıdır; her amaca tek bir bütçe-EBM oranı uymaz.
16. **Marka kampanyalarındaki marka dışı terimler:** Marka kampanyasının arama terimlerinde sızmış genel, markasız sorguları oku. Bunları marka dışına taşı ki marka ROAS'ı yeni müşteri harcamasıyla şişmesin.
17. **Teklif stratejisi: marka dışı** *(Arama, PMax, Alışveriş, Demand Gen)*: Stratejiyi hacme ve hedefe uydur: değer bazlı teklif dönüşüm verisi ister; zayıf kampanyalar önce manuel veya hedef EBM isteyebilir. Düşük hacimde uyumsuz strateji öğrenmeden çıkamaz.

## Arama

18. **Genişleme için yeni arama terimleri:** Arama terimleri raporundan doğrudan hedeflenmeyen ama dönüşen sorguları çıkar; kelimelere dönüştür ve dili ürün başlıklarına ve içeriğe geri besle. (Aynı rapor 3. maddeyi de belirler; bir kez çek, ikisinde kullan.)
19. **Reklam metni performansı:** Gösterime göre tıklama oranını, reklam gücünü ve zayıfların yenilenip yenilenmediğini kontrol et. Zayıf metin, bir dönüşüme mal olmadan önce Kalite Puanı üzerinden TBM'yi yükseltir.
20. **Marka anahtar kelimelerinin eşleme türleri:** Marka koruma kelimeleri yalnız tam veya sıralı eşleme olmalı. Markada geniş eşleme, marka bütçesinin gevşek ilişkili, düşük niyetli sorgulara harcanmasına yol açar.
21. **Marka reklam metni kalitesi:** Marka reklamlarının tutarlı biçimde, ayırt edici avantajlarla (ücretsiz kargo eşiği, taksit, hızlı teslim, iade kolaylığı) başladığını ve kampanya takvimini (Efsane Cuma, 11.11, bayramlar) izlediğini doğrula. Marka en yüksek niyetli yüzeyindir; genel bir marka metni hazır kitlede az dönüştürür.
22. **Kalite Puanı:** Düşük puan aynı teklifte daha yüksek TBM ve daha düşük sıra demektir. Onu bir teşhis olarak oku (beklenen TO, reklam alaka düzeyi, açılış sayfası deneyimi), oynanacak bir metrik olarak değil.

## Performance Max

23. **PMax sinyalleri:** Öğe gruplarının gerçekten kitle sinyali taşıdığını (arama temaları ve müşteri listesi) kontrol et; boş sinyal alanları değil. Sinyaller tavsiye niteliğindedir, kesin değildir, ama boş bırakmak gerçek bir optimizasyon kaldıracını kaybettirir.
24. **PMax'te ürün reklamı payı:** PMax içinde parayı genellikle ürün reklamları getirir. PMax harcamasının anlamlı bir kısmının oraya gittiğini (hesap raporu veya ürün düzeyi veriyle) ve düşük niyetli görüntülü/video yerleşimlere kaçmadığını doğrula. Türkiye'de ürün reklamlarının hangi yüzeylerde göründüğü yukarıdaki nota bağlıdır.

## Açılış sayfası

25. **Karşılaştırma sayfası hunisi:** Markayı ayrı bir alan adında ilk sıraya koyan liste tipi bir inceleme sayfası var mı bak; orijinal pakete göre Alışveriş/PMax'in yönlendirebileceği, soğuk trafik için kanıtlanmış bir huni. Türkiye'de dikkat: reklam veren tarafından hazırlanan "bağımsız inceleme" görünümlü sayfa örtülü reklam sayılabilir ve "reklam" olduğu açıkça anlaşılmalıdır (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`; hukuki tavsiye değildir). Yoksa bunu bir fırsat olarak işaretle, eksik olarak değil.
26. **Rakiple karşılaştırma sayfaları:** Karşılaştırma aşamasındaki talebi yakalayan "biz ve onlar" sayfaları. Yokluğu bir kusur değil fırsattır. Türkiye'de reklamlarda rakibin adı, markası ve logosuna yer verilemez ve karşılaştırma iddiaları kanıtlanmalıdır (aynı referans); sayfayı reklamın hedefi yapmadan önce bunu kontrol ettir. Sayfaların kendisi: `pazarlama:karsilastirma-sayfalari` (henüz yayımlanmadıysa orijinal paketteki `competitors`).
27. **Advertoryaller:** Soğuk Google trafiğinin yalnız çıplak ürün sayfasıyla değil, hikâye anlatan, editoryal havalı sayfalarla karşılanıp karşılanmadığını kontrol et. Advertoryal de "reklam" olduğu açıkça belli olacak biçimde yapılmalı (aynı referans).
28. **Açılış sayfası optimizasyonu:** Reklamın vaadinin (teklif, fiyat, yıldız ürün) açılış sayfasında ekranın üst kısmında açıkça göründüğünü doğrula. Reklam ile sayfa arasındaki iz kopukluğu, teklif ne olursa olsun tıklamayı boşa harcar; en yüksek kaldıraçlı tıklama sonrası düzeltmedir. Ayrıntı: `pazarlama:donusum-optimizasyonu`.

## Demand Gen

29. **Biçime göre performans:** Demand Gen sonuçlarını ağa göre (Shorts, In-Stream, In-Feed, Discover, Gmail, Görüntülü) böl ve hangi biçimin verimli dönüşüm getirdiğini bul; karma bir Demand Gen sayısı kazananı da kaybı da gizler. Not: Google'a göre görüntülü reklam kampanyaları 2026'dan itibaren aşamalı olarak Demand Gen'e taşınıyor ([Google Ads: görüntülü kampanyaların Demand Gen'e geçişi](https://support.google.com/google-ads/answer/17051545), İngilizce); taşınan kampanyalar yeni adla görünebilir, eski performansla karşılaştırırken bunu hesaba kat.
30. **Soğuk trafik için test (quiz) hunisi** *(Açılış sayfası)*: Bir quiz hunisi soğuk Google/Demand Gen trafiğini kişiselleştirilmiş bir yolla ısıtır ve bölümlere ayırır. Yokluğu işaretlenecek bir yeni müşteri hunisi boşluğudur. Quizde kişisel veri topluyorsan aydınlatma metni ve onay gerekir (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`).
31. **Demand Gen demografisi:** Performansı yaşa, cinsiyete, ebeveynlik durumuna ve (varsa) hane geliri aralığına göre incele; yanlış gösterimleri yakala ve hariç tutma/teklif ayarlarını besle. Hangi demografik ayrımların Türkiye'de kullanılabildiğini hesabından kontrol et.
32. **Huni üstü kampanya** *(Arama)*: Ürünü henüz tanımayan soğuk kitlelere ulaşan bir şey olduğunu doğrula; çıplak bir bilinirlik amacıyla değil, bir dönüşüm hedefiyle. Yalnız huni altına yatırım yapan hesaplar mevcut talepte tavana vurur.

---

## 1. ve 3. maddeler için derinlemesine inceleme

Bu iki kontrol çoğu hesapta en çok parayı bulur. Biri kalırsa daha derin sürümü çalıştır.

### Dönüşüm sinyali denetimi (madde 1)

1. madde dönüşümlerin doğru sayılıp sayılmadığını sorar. Bu ise teklif sisteminin doğru eylemlerden öğrenip öğrenmediğini sorar. Akıllı teklif "Dönüşümler" sütununa giren her şeye göre optimize eder; oraya giren ucuz bir eylem hesabı ondan daha fazla almaya eğitir. Kurulum mekaniği `pazarlama:donusum-takibi` → `references/google-ads.md` dosyasındadır; burası denetimdir.

Her etkin dönüşüm eylemini kategorisi, sayım ayarı (bir veya her), değeri (sabit veya dinamik), birincil/ikincil durumu ve son hacmiyle çek. Sonra kontrol et:

1. **Teklifi besleyen düşük niyetli eylemler.** Bülten kaydı, sayfa görüntüleme, kaydırma derinliği, lead hesabında sepete ekleme, WhatsApp düğmesi tıklaması veya satış ekibinin lead saymayacağı her form. Biri birincilse teklif sistemi ona göre optimize ediyordur.
2. **Çift sayım.** Aynı olayın iki kez takip edilmesi (GA4 içe aktarımı ve yerel etiket, bir teşekkür sayfasında iki etiket, ödeme onayı öncesi ve sonrası iki tetikleme) veya bir kişinin birden fazla gönderebildiği lead eyleminin "her" olarak sayılması.
3. **Değer uyuşmazlıkları.** Gerçek değeri değişen bir eylemde sabit değer (farklı sepet tutarlı satın almalar, farklı büyüklükte kapanan lead'ler) veya marjı ya da kapanma oranını yansıtmayan değerler. Değerlerin KDV ve kargo dâhil mi hariç mi olduğu her platformda aynı olmalı.
4. **Birincil ve ikincil.** Yalnız geliri veya nitelikli satış fırsatını izleyen eylemler birincil olmalı. Kalanını ikincil (yalnız gözlem) tut ki raporlayabilesin.
5. **Lead toplayan hesaplarda lead kalitesi.** Son dönüşümlerden bir örneği CRM sonuçlarıyla eşleştir. Bir eylemin lead'leri nadiren satış fırsatına dönüşüyorsa teklif sistemine öğretmemeli.

Lead veya gelir kalitesini en çok iyileştirecek tek değişiklikle ve yapmadan önce neyin doğrulanacağıyla bitir. Hangi eylemlerin birincil olduğunu değiştirmek, Google'a göre onları kullanan teklif stratejilerinde öğrenme durumunu tetikleyebilir ([Smart Bidding öğrenmesi](https://support.google.com/google-ads/answer/13020501), İngilizce); bu yüzden onaya taslak olarak sun ve yoğun bir dönemin (Efsane Cuma, bayram öncesi) dışına zamanla.

### Boşa harcama ve negatifler (madde 3)

Son 30-60 günün arama terimleri raporuyla (Görüntülü, PMax veya Demand Gen için yerleşim raporuyla):

1. **Harcaması hedef EBM'nin üstünde ve dönüşümü sıfır olan terim ve yerleşimleri işaretle.** Düşük harcamalı terimlere israf demeden önce [google-ads-verisini-okumak.md](google-ads-verisini-okumak.md)'deki başa baş dönüşüm oranı hesabını yap.
2. **Nedene göre grupla:** alakasız niyet, yanlış coğrafya, değersiz yerleşimler, istemediğin rakip terimleri, iş arayanlar vb.
3. **Listeyi ikiye böl:**
   - **Hemen eklenebilir:** sattığın hiçbir şeyle açıkça ilgisi olmayanlar.
   - **Hariç tutmadan önce kontrol et:** markaya yakın terimler, huni üstü araştırma sorguları ve sonraki bir dönüşüme yardım edebilecek her şey. Bunlar insan kararı ister.
4. **Her listenin geçen dönem ne kadar tasarruf ettireceğini topla.** Listenin incelenmesini sağlayan sayı budur.

Negatifler onaya taslak olarak kalır. Her adaya aşırı engelleme incelemesini uygula ([denetim-korkuluklari.md](denetim-korkuluklari.md)) ve eşleme mekaniğini (negatif geniş eşleme bütün kelimeleri ister, yakın varyasyonları ve Türkçe ekli halleri kapsamaz) [google-arama-rehberi.md](google-arama-rehberi.md)'den kontrol et.

---

## Toparlama

- Yalnız doğrulanmış maddeleri puanla. **Sağlığı** (doğrulanmış kontrollerde geçti/kaldı oranı) ve **kanıt kapsamını** (doğrulayabildiğin uygulanabilir kontrollerin payı) iki ayrı sayı olarak sun; asla birleştirme.
- Kapsam %60'ın altındaysa tek bir sağlık puanı yerine bulguları ve bilinmeyenleri raporla (kapsam bantları: [denetim-korkuluklari.md](denetim-korkuluklari.md)).
- Her bilinmeyeni, çözmek için gereken kanıtla birlikte listele (genellikle: arama terimleri raporu, Merchant Center erişimi, dönüşüm eylemi ayarları veya hesap düzeyinde PMax/Demand Gen raporları).
- Kalanları taslak düzeltme olarak sun (mevcut durum → önerilen değişiklik → beklenen etki → geri alma) ve yalnız açık onayla uygula.

---

*Orijinal pakete göre bu liste, ECHELONN'un herkese açık Google Ads Audit Checklist'inden (Jackson Blackledge, ECHELONN.IO) bu skill'in diline uyarlanmıştır; madde yapısı onlara aittir, açıklamalar ve puanlama yeniden yazılmıştır. 1. ve 3. maddelerin derin incelemeleri Marek Dąbrowski'nin "The Paid Ads Operator's Guide to Claude" (Adlume, 2026-07-16) çalışmasındaki dönüşüm sinyali denetimi ve boşa harcama bulucusundan yeniden ifade edilmiştir.*
