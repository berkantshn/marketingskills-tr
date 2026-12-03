# Mobil Abonelik Uygulamalarında Ödeme Duvarı

Tüketiciye yönelik iOS ve Android abonelik uygulamaları (spor ve fitness, dil öğrenme, odaklanma, meditasyon, belge tarayıcı gibi) SaaS yükseltme ekranlarından farklı işler. Ödeme mağaza üzerinden alınır, ödeme duvarı genellikle ilk kullanım akışının (onboarding) içinde durur ve gelirin büyük kısmı ilk gün satılan yıllık plandan gelir. Bu dosyayı bu tür uygulamalar için kullan; metin, tasarım ve test konusunda ana skill yine geçerlidir.

Mağaza kuralları sık değişir. Bu dosyadaki mağaza bilgileri aşağıda bağlantısı verilen resmî Apple ve Google belgelerinden Kasım 2026'da alındı; yayına çıkmadan önce aynı sayfalardan güncel hâlini kontrol et.

## İçindekiler

- Yerleşim: ilk kişisel sonuçtan sonra
- Sert ödeme duvarı mı, freemium mu?
- Planların sunumu
- Türkiye mağazasında fiyat
- Deneme süresi
- Tek bir vazgeçme teklifi
- Mağaza komisyonu
- Web'den ödeme ve uygulamadan yönlendirme
- Mevcut abonelerde fiyat artışı
- İndirme başına gelir
- Mağaza incelemesi kontrol listesi

## Yerleşim: ilk kişisel sonuçtan sonra

Yaygın kalıp şudur: **ilk kullanım akışı → kişisel sonuç → ödeme duvarı**. İlk kullanım akışı kullanıcının hedefine dair birkaç soru sorar, uygulama ona özel bir şey gösterir (bir program, bir puan, ilk analiz) ve ödeme duvarı bu sonuç ekrandayken gelir. Sonuç, ödeme duvarının dayandığı değer anıdır. Uygulama ilk açıldığında, henüz kişisel hiçbir şey olmadan çıkan bir ödeme duvarı, gösterecek hiçbir şeyi yokken para ister.

Örnek: Bir dil öğrenme uygulaması seviye testini ve "günde 15 dakikayla 3 ayda B1" planını gösterir; ödeme duvarı bu planın altında açılır ve başlığı plana atıf yapar.

## Sert ödeme duvarı mı, freemium mu?

Sert ödeme duvarı (deneme veya satın alma olmadan temel kullanım yok) ve freemium (sınırlı ücretsiz plan) ikisi de meşrudur. Orijinal paketin aktardığı RevenueCat "State of Subscription Apps 2026" raporuna göre sert ödeme duvarlı uygulamalar ilk 35 günde freemium uygulamalara göre kabaca beş kat fazla kullanıcıyı ücretliye geçirirken, yıllık abonelerin bir yıllık elde tutma oranı iki grupta neredeyse aynıydı. Bu küresel bir veridir, Türkiye'ye özgü değildir; kendi verinle sına. Ücretsiz plan, paylaşımı veya ağızdan ağıza yayılmayı besliyorsa yine mantıklıdır. Ücretsiz plan tutuyorsan limiti günlük koy; limit bir ay sonra değil, alışkanlığın içinde hissedilsin.

## Planların sunumu

1. **Yıllık planı öne koy**, haftalık veya aylık karşılığını yardımcı metin olarak yaz ("haftalık yaklaşık X TL; yıllık Y TL olarak tek seferde ödenir"). Faturalanacak tutar ve dönem net kalmalı; kırılım yalnız bir çerçevedir, onun yerini tutmaz. Apple, satın alma akışında faturalanacak tutarın fiyatla ilgili en belirgin öğe olmasını istiyor (kaynak aşağıda).
2. **En fazla bir kısa seçenek** (haftalık veya aylık) koy; kıyas noktası olarak.
3. **Fiyatları mağaza ülkesine göre yerelleştir**; tek bir fiyatı kurla çevirme (bkz. "Türkiye mağazasında fiyat").
4. **Fiyatı, plan karmasını, deneme süresini ve tasarımı uzaktan test et**, ki her değişiklik için uygulama sürümü çıkarmak gerekmesin. Superwall, RevenueCat Paywalls ve Adapty gibi ödeme duvarı platformları bunu yapar; teknik altyapına uyana göre seç.

Hangi fiyatın konacağı, yıllık planın ne kadar indirimli olacağı ve mağaza komisyonu sonrası net gelir için `pazarlama:fiyatlandirma`.

## Türkiye mağazasında fiyat

Resmî belgelerde doğrulananlar:

- **Apple:** Otomatik yenilenen abonelikler mağaza ülkesine (storefront) göre fiyatlandırılabilir ve her para biriminde 800 fiyat noktası arasından seçilir; istek üzerine ek yüksek fiyat noktaları açılabilir. App Store Connect, vergileri ve döviz kurlarını hesaba katarak bütün ülkeler için karşılaştırılabilir fiyatlar önerir; istediğin ülkeye ayrı fiyat girebilirsin. Apple'a göre bir ülkede vergi değişikliği veya kur ayarlaması olduğunda abonelik fiyatları, sen bu değişikliği kullanıcıya yansıtmaya karar vermedikçe genellikle etkilenmez. App Store Connect'teki varsayılan fiyatlar, Apple'ın tahsil edip ödediği vergiler dâhildir. Kaynak: https://developer.apple.com/app-store/subscriptions/ ve https://developer.apple.com/help/app-store-connect/manage-subscriptions/manage-pricing-for-auto-renewable-subscriptions (İngilizce)
- **Google Play:** Fiyatı tüm ülkeler için veya ülke ülke belirleyebilirsin. Play, girdiğin temel fiyatı günün kuru ve ülkeye özgü fiyat alışkanlıklarıyla yerel para birimine çevirir; bazı ülkelerde vergiyi ekler. Her para birimi için izin verilen fiyat aralıkları ayrı bir listede yayımlanır. Kaynak: https://support.google.com/googleplay/android-developer/answer/6334373 (İngilizce)

Pratikte:

- Türkiye fiyatını otomatik dönüşüme bırakma; Türkiye'deki alım gücüne göre **elle belirle** ve iki mağazada tutarlı tut.
- Mağazanın Türkiye için sunduğu fiyat noktalarını ve izin verilen aralığı App Store Connect ve Play Console'da gör; buraya hafızadan kademe veya tutar yazma.
- Ödeme duvarında gösterdiğin fiyatı koddan değil, mağazanın döndürdüğü yerel fiyattan oku; elle yazılmış TL tutarı mağaza fiyatıyla çelişebilir.
- Tüketiciye gösterilen fiyat vergiler dâhil olmalıdır; mağazanın gösterdiği fiyatın vergi dâhil olup olmadığını kontrol et. Kural için `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`. Hukuki tavsiye değildir.

## Deneme süresi

- **Yıllık plana ücretsiz deneme koy** ve deneme bitmeden önce bir hatırlatma planla. Habersiz yenileme; iade talebi, tek yıldızlı yorum ve ters ibraz (chargeback) getirir.
- **Deneme süresi bir test konusudur, varsayılan değil.** Orijinal paketin aktardığı RevenueCat 2026 verisine göre uzun denemeler (17 gün ve üstü), dört gün veya daha kısa denemelere göre medyanda daha yüksek oranda ücretliye dönüyor; karşılığında gelir daha geç geliyor. Değeri bir iki günde hissettiren uygulamaya kısa deneme, bir haftada oturan alışkanlığa uzun deneme uyar.
- **Mağazanın deneme kuralları:** Apple, ücretsiz deneme için satın alma akışında denemenin ne kadar süreceğinin ve bitince faturalanacak fiyatın açıkça gösterilmesini istiyor; ayrıca bir abonelik grubunda kullanıcı başına bir tanıtım teklifi kullanılabiliyor (kaynak: https://developer.apple.com/app-store/subscriptions/, İngilizce). Google Play, kayıttan önce teklifin süresinin, fiyatının ve kapsadığı içeriğin, denemenin ücretli aboneliğe nasıl ve ne zaman döneceğinin, ücretli aboneliğin fiyatının ve nasıl iptal edileceğinin anlatılmasını istiyor (kaynak: https://support.google.com/googleplay/android-developer/answer/9900533, İngilizce).
- **Türk mevzuatı:** Denemeden ücretli plana geçiş, otomatik yenileme ve cayma hakkının dijital hizmetlerdeki istisnası birlikte düşünülmeli. Reklam Kurulu, ödeme bilgisi alıp süre sonunda kendiliğinden ücretli aboneliğe geçiren kurgulara "ücretsiz deneme" denmesini yanıltıcı buldu; mağazanın "free trial" teklifini Türkçe ekranda aboneliğin başladığını açıkça söyleyen dille ("İlk 7 gün ücretsiz, sonra yıllık X TL") anlat ve planı önceden seçili getirme. Cayma istisnasında onayın biçimi ve mağaza üzerinden satışta sorumluluğun geliştirici ile mağaza arasında nasıl paylaşıldığı hâlâ teyit bekliyor. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 5, 10 ve 12, `references/teyit-gerekenler.md`. Hukuki tavsiye değildir.

## Tek bir vazgeçme teklifi

Kullanıcı deneme başlatmadan ödeme duvarını kapattığında, tek seferlik indirimli bir yıllık teklif yaygın bir hamledir. Bunu her kapatışta değil **bir kez** göster ve ana skilldeki kurallarla tutarlı tut ("hayır"a saygı, sahte geri sayım yok). Teklifte "eski fiyat" veya indirim oranı gösteriyorsan indirimli satış kurallarına uy: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`. Hukuki tavsiye değildir.

Apple; teklif kodları (offer codes), uygulama içi promosyon teklifleri ve eski aboneleri geri kazanma (win-back) teklifleri sunuyor (kaynak: https://developer.apple.com/app-store/subscriptions/, İngilizce). Teklif kurgusu için `pazarlama:teklif-tasarimi`.

## Mağaza komisyonu

Komisyonlar ülkeye ve programa göre değişir ve sık güncellenir. Aşağıdakiler Kasım 2026 itibarıyla resmî sayfalarda okunanlardır; modellemeden önce güncel koşulları kontrol et.

- **Apple:** App Store Small Business Program'a katılan ve önceki takvim yılında toplam 1 milyon ABD doları ve altında hasılat elde eden geliştiriciler (ve App Store'a yeni gelen geliştiriciler), ücretli uygulamalarda ve uygulama içi satın alımlarda indirimli %15 komisyon öder; eşik aşılırsa sonraki satışlara standart oran uygulanır (kaynak: https://developer.apple.com/app-store/small-business-program/, İngilizce). Standart oranı ve aboneliğin ilk yılından sonraki oranı Apple'ın güncel geliştirici sözleşmesinden kontrol et.
- **Google Play:** Yeni ücret yapısı 30 Haziran 2026'da ABD, Birleşik Krallık ve Avrupa Ekonomik Alanı'nda, 30 Eylül 2026'da Avustralya ve Japonya'da başladı. Türkiye bu listede yok; Play'in sayfasına göre diğer pazarlarda, güncellenen ücretler küresel olarak yayılana kadar eski yapı geçerli ve otomatik yenilenen aboneliklerde hizmet bedeli %15 (kaynak: https://support.google.com/googleplay/android-developer/answer/112622, İngilizce). Türkiye'ye geçiş tarihi açıklandığında modeli güncelle.

Net gelir hesabı (KDV, mağaza komisyonu, iade) için `pazarlama:fiyatlandirma` skill'indeki net gelir şablonunu kullan.

## Web'den ödeme ve uygulamadan yönlendirme

Orijinal pakette anlatılan **web'den uygulamaya huni** (reklam → web'de ilk kullanım testi → web'de ödeme duvarı → indirme bağlantısı) ödemeyi mağazanın dışına taşır ve ilk kullanım akışını uygulama sürümü çıkarmadan test etmeyi sağlar; ama reklam ile uygulama arasına bir adım ekler. Türkiye'de web tarafında ödeme iyzico, PayTR, Param gibi altyapılarla alınır; web satışında mesafeli satış ön bilgilendirmesi, abonelik iptal yolu ve fatura (e-Arşiv / e-Fatura) senin sorumluluğundadır (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`; hukuki tavsiye değildir).

Uygulamanın **içinden** web'e yönlendirme ayrı bir konudur:

- **Apple:** İnceleme kuralları 3.1.1(a) ve 3.1.3'e göre ABD mağazası dışında (Türkiye dâhil) uygulamada ve meta verilerinde, kullanıcıyı uygulama içi satın alma dışındaki bir ödeme yoluna yönlendiren düğme, harici bağlantı veya eylem çağrısı bulunamaz; istisnalar yalnız bu kurallarda tanımlanan özel izinlerle mümkündür. Uygulama dışında (ör. e-posta ile) kullanıcılara başka ödeme yollarını duyurmak serbesttir. Birden çok platformda çalışan uygulamalar, web'de satın alınan aboneliğe uygulamada erişim verebilir; ancak aynı öğelerin uygulama içi satın alma olarak da sunulması gerekir (3.1.3(b)). Kaynak: https://developer.apple.com/app-store/review/guidelines/ (İngilizce)
- **Google Play:** Uygulama dışı ödeme ve harici bağlantı programları ülkeye göre farklıdır; Türkiye için geçerli olup olmadığını Play'in güncel ödeme politikasından kontrol et. Hizmet bedeli sayfası, yeni yapının geçerli olduğu bölgelerde web bağlantısıyla yapılan ödemelere de ücret uygulandığını belirtiyor (kaynak: https://support.google.com/googleplay/android-developer/answer/112622, İngilizce).

Web hunisini kurmadan önce her iki mağazanın Türkiye için güncel yönlendirme kuralını oku.

## Mevcut abonelerde fiyat artışı

Enflasyon nedeniyle Türkiye'de abonelik fiyatını düzenli güncellemen gerekecek; mağazalar bunu kendi akışlarıyla yönetir:

- **Apple:** Fiyat artışında Apple abonelere bildirim, e-posta ve uygulama içi mesaj gönderir. Bazı artışlar abonenin onayını gerektirir; onaylamayanın aboneliği mevcut dönemin sonunda sona erer. Mevcut aboneleri eski fiyatta tutup yalnız yeni abonelere yeni fiyat uygulayabilirsin. Onay gerekip gerekmediği; abonenin bulunduğu bölgeye, artışın büyüklüğüne ve son on iki ayda başka artış olup olmadığına bağlıdır. Kaynak: https://developer.apple.com/app-store/subscriptions/ ve https://developer.apple.com/help/app-store-connect/manage-subscriptions/manage-pricing-for-auto-renewable-subscriptions (İngilizce)
- **Google Play:** Fiyatı değiştirdiğinde mevcut aboneler varsayılan olarak eski fiyatta kalır (legacy price cohort). Onları yeni fiyata taşırsan artış varsayılan olarak onay gerektirir; onaylamayan kullanıcının aboneliği yeni fiyatın uygulanacağı ilk yenilemede iptal olur. Onay gerektirmeyen (opt-out) artış yalnız bazı ülkelerde, tutar ve sıklık sınırlarıyla mümkündür. Kaynak: https://developer.android.com/google/play/billing/price-changes (İngilizce)

Onay isteyen artışlar churn'e dönüşebilir; tahmininde onaylamayacak aboneleri de hesaba kat ve artışı uygulama içinde kendi mesajınla önceden duyur. Duyuru metni ve enflasyon güncellemesi takvimi için `pazarlama:fiyatlandirma`; Türk mevzuatında dijital abonelikte fiyat artışı için belirlenmiş bir bildirim süresi yok; güvenli yol artışı yürürlükten makul süre önce bildirmek ve kabul etmeyene cezasız, kolay iptal sunmaktır. Asgari süre ve "çok yüksek" artışın ölçüsü hâlâ teyit bekliyor (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 14, `references/teyit-gerekenler.md`; hukuki tavsiye değildir).

## İndirme başına gelir

```
indirme başına gelir = deneme başlatma oranı × denemeden ücretliye geçiş oranı × yıllık fiyat × (1 − mağaza komisyonu oranı)
```

Orijinal pakette bir kurucunun çalışma tahmini olarak geçen oranlar: indirenlerin %30'u deneme başlatır, denemelerin %30'u ücretliye geçer. Bu, komisyon öncesi indirme başına gelirin yıllık fiyatın yaklaşık %9'u olması demektir. Bunu bir ölçüt değil, ilk haftalarda kendi verinle değiştireceğin bir başlangıç varsayımı olarak kullan. İndirme başına gelir, reklamda veya içerik üreticilerine (influencer) yükleme başına ne kadar ödeyebileceğini söyler. Türkiye'de yıllık fiyat yurt dışından düşük olduğu için yükleme başına ödeyebileceğin tutar da düşer; reklam bütçesini bu orana göre kur.

## Mağaza incelemesi kontrol listesi

- [ ] Abonelik adı ve süresi, dönem boyunca sunulan içerik veya hizmet ekranda (Apple)
- [ ] Tam yenileme fiyatı açık, belirgin ve yerel para biriminde; faturalanacak tutar fiyatla ilgili en belirgin öğe (Apple)
- [ ] Ücret, fatura dönemi ve otomatik yenileme koşulları ek adım gerektirmeden görünüyor (Google Play)
- [ ] Deneme varsa süresi ve bitince faturalanacak fiyat yazıyor; denemenin ücretli aboneliğe otomatik döneceği açık (Apple, Google Play)
- [ ] Kullanım koşulları (EULA) ve gizlilik politikası bağlantıları uygulamada ve mağaza meta verilerinde (Apple)
- [ ] Mevcut aboneler için oturum açma veya satın alımları geri yükleme yolu (Apple)
- [ ] Aboneliğin nasıl yönetileceği ve iptal edileceği açıkça anlatılıyor (Google Play)
- [ ] Görünür bir kapatma düğmesi; teklifi kabul etmeden devam edilebildiği belli (Google Play); karanlık kalıp yok
- [ ] Metinler ve fiyat koşulları eksiksiz Türkçe; yarım yerelleştirme yok (Google Play)
- [ ] Ödeme ekranında kullanıcıya ne alacağı somut anlatılıyor (Apple 3.1.2(c))
- [ ] Deneme bitiş hatırlatması planlandı
- [ ] `paywall_viewed`, `trial_started` ve `subscription_started` olayları ödeme ekranı varyant kimliğiyle birlikte gönderiliyor

Kaynaklar: https://developer.apple.com/app-store/subscriptions/ , https://developer.apple.com/app-store/review/guidelines/ , https://support.google.com/googleplay/android-developer/answer/9900533 (İngilizce). Mağaza inceleme ekipleri bu listedeki maddeleri sıkı uygular; yayından önce güncel metinleri oku.

---

*Kalıplar orijinal paketin Blake Anderson'ın ai-app-playbook'undan (MIT, Ekim 2026) uyarladığı içerikten; dönüşüm ve deneme süresi verileri RevenueCat'in State of Subscription Apps 2026 raporundan; mağaza kuralları ve komisyonlar yukarıda bağlantısı verilen resmî Apple ve Google sayfalarından (Kasım 2026) alınmıştır.*
