# Türkçe Ödeme Duvarı Metni Örnekleri

Ödeme ekranında kullanılabilecek hazır Türkçe metinler. Her örnek önce "sen", sonra "siz" hitabıyla verilir. Hitabı `.agents/urun-pazarlama.md` dosyasındaki **Marka sesi** → **Hitap** alanından al ve bütün ekranda, bildirimde ve e-postada aynı hitabı kullan. Tutarlar yer tutucudur (`X TL`); gerçek fiyatı mağazanın veya ödeme altyapının döndürdüğü güncel fiyattan yaz, metne elle sabitleme.

## Yazım ilkeleri

- **Kısa ve somut yaz.** "Hayatınızı kolaylaştıracak premium deneyimi keşfedin" yerine "Sınırsız fatura kes, raporları Excel'e aktar".
- **Çeviri kokan kalıplardan kaçın:** "sadece X değil, aynı zamanda Y", "X'in gücünü keşfedin", "bir sonraki seviyeye taşıyın", art arda ünlem, gereksiz emoji.
- **Hitabı karıştırma.** Başlıkta "sen", düğmede "siz" olmasın. Düğmelerde emir kipi hitapla uyumlu olsun: "Başla" / "Başlayın".
- **Türkçe karakterleri ve ekleri doğru yaz.** Kesme işareti özel adlarda kullanılır: "Pro'ya geç", "Premium'a geçin". Plan adı küçük harfle yazılan bir kelimeyse kesme yok: "artı plana geç".
- **Ücretsiz dediğin şeyin koşulunu aynı yerde yaz.** Ücretsiz dönem sonunda otomatik ücretli plana dönüyorsa bu, "ücretsiz" kelimesinin hemen yanında görünür. Kart bilgisi alıp kendiliğinden ücretli aboneliğe geçiren kurguya "ücretsiz deneme" deme; Reklam Kurulu bunu yanıltıcı buldu. "İlk 7 gün ücretsiz" gibi aboneliğin başladığını söyleyen dili kullan (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`, `references/tuketici-ve-abonelik.md` bölüm 12; hukuki tavsiye değildir).
- **Suçluluk duygusuna oynama.** "Hayır, verimli olmak istemiyorum" gibi ret düğmeleri güveni bozar.

## Başlıklar

| Durum | Sen | Siz |
|---|---|---|
| Özellik kilidi | Raporları Excel'e aktarmak Pro'da | Raporları Excel'e aktarmak Pro planda |
| Kullanım limiti | Bu ayki 20 faturanın hepsini kestin | Bu ayki 20 fatura hakkınızın tamamını kullandınız |
| Deneme bitişi | Ücretsiz dönemin 3 gün sonra bitiyor | Ücretsiz döneminiz 3 gün sonra bitiyor |
| Kişisel sonuç (mobil) | Planın hazır: günde 15 dakikayla 3 ayda B1 | Planınız hazır: günde 15 dakikayla 3 ayda B1 |
| Ücretli üyelik (e-ticaret) | Bu siparişte kargoya X TL ödedin; üyelikle kargo bedava | Bu siparişte kargoya X TL ödediniz; üyelikle kargo ücretsiz |

## Eylem çağrıları (CTA)

| Sen | Siz |
|---|---|
| Aboneliği başlat, ilk 7 gün ücretsiz | Aboneliği başlatın, ilk 7 gün ücretsiz |
| Pro'ya geç | Pro'ya geçin |
| Sınırsız faturaya başla | Sınırsız faturaya başlayın |
| Pro ile devam et | Pro ile devam edin |
| Yıllık planı seç | Yıllık planı seçin |

"7 gün ücretsiz dene" yalnız kart istemeyen ve süre sonunda kendiliğinden biten bir denemede uygundur.

Çıkış yolu: "Şimdi değil", "Ücretsiz devam et" / "Ücretsiz devam edin", "Sonra hatırlat" / "Daha sonra hatırlatın".

## Fiyat ve yenileme açıklaması

Mobil abonelikte mağazalar; yenileme fiyatının, sürenin, deneme varsa süresinin ve bitince alınacak ücretin, otomatik yenilemenin ve iptal yolunun ekranda açıkça görünmesini istiyor (kaynaklar: [mobil-abonelik-odeme-duvarlari.md](mobil-abonelik-odeme-duvarlari.md)). Aşağıdaki metinler bu bilgileri sade bir dille verir; mağazanın güncel kuralına ve hukukçunun görüşüne göre uyarla.

**Yıllık plan, denemeli (sen):**
> İlk 7 gün ücretsiz, sonra yıllık X TL (KDV dâhil). İlk 7 gün bitmeden iptal etmezsen aboneliğin her yıl otomatik yenilenir ve X TL ücretlendirilir. İstediğin zaman App Store / Google Play abonelik ayarlarından iptal edebilirsin.

**Yıllık plan, denemeli (siz):**
> İlk 7 gün ücretsiz, ardından yıllık X TL (KDV dâhil). İlk 7 gün bitmeden iptal etmezseniz aboneliğiniz her yıl otomatik olarak yenilenir ve X TL ücretlendirilir. Dilediğiniz zaman App Store / Google Play abonelik ayarlarından iptal edebilirsiniz.

**Aylık plan, web'den ödeme (sen):**
> Aylık X TL (KDV dâhil), her ay kartından otomatik çekilir. Hesap > Abonelik sayfasından tek dokunuşla iptal edebilirsin.

İptalden sonra kalan dönemin ne olacağını (kullanım devam mı ediyor, kalan tutar iade mi ediliyor) kendi akışına göre ekle. Web'den satılan abonelikte fesih ve iade kuralları senin sorumluluğundadır: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`. Hukuki tavsiye değildir.

**Haftalık karşılık gösterimi:**
> Yıllık X TL, tek seferde ödenir (haftada yaklaşık Y TL)

Haftalık karşılık parantez içinde ve daha küçük durur; faturalanacak tutar en belirgin fiyat bilgisidir.

Türk mevzuatı açısından: Belirli süreli bir abonelik, süre bitmeden tüketicinin talebi veya onayı alınmadan uzatılamaz; onaysız sunulan hizmet için bedel istenemez. Yükümlülük ayrı bir bildirim değil, onaydır. Bu yüzden "otomatik yenilenir" demek tek başına yeterli güvence değildir; yıllık planda süre bitmeden kullanıcıdan yenileme onayı alan bir akış kur. Mağaza üzerinden satışta ve aylık planlarda kuralın nasıl uygulanacağı hâlâ teyit bekliyor; bunu hukukçuyla netleştir. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 7 ve `references/teyit-gerekenler.md`. Hukuki tavsiye değildir.

## Deneme bitişi hatırlatması

Bu iletiler yalnız aboneliğin durumunu bildirdiği sürece bilgilendirme iletisidir. İçine indirim kodu veya başka bir ürünün tanıtımını eklersen ticari ileti olur; önceden onay ve İYS kontrolü gerekir (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`; hukuki tavsiye değildir).

**Bildirim / SMS (sen):**
> Ücretsiz dönemin 3 gün sonra, 12 Aralık'ta bitiyor. Sonra kartından yıllık X TL çekilir. Devam etmek istemiyorsan abonelik ayarlarından iptal edebilirsin.

**E-posta konu satırı (siz):**
> Ücretsiz döneminiz 12 Aralık'ta bitiyor

**E-posta gövdesi (siz):**
> Ücretsiz dönemde 34 fatura kestiniz ve 3 raporu Excel'e aktardınız. 12 Aralık'ta kartınızdan yıllık X TL (KDV dâhil) çekilecek. Pro'yu kullanmaya devam etmek için bir şey yapmanız gerekmiyor. Devam etmek istemiyorsanız Hesap > Abonelik sayfasından iptal edebilirsiniz.

## Vazgeçme teklifi

Bir kez gösterilir; gerçek bir son tarihi yoksa geri sayım koyma.

**Sen:**
> Bugünlük bir teklif: İlk yılın X TL yerine Y TL. Teklif bu ekranı kapattığında sona erer.

**Siz:**
> Size özel bir teklif: İlk yıl X TL yerine Y TL. Teklif bu ekran kapandığında sona erer.

"X TL yerine" ifadesi bir indirim beyanıdır; X, gerçekten uygulanan fiyat olmalıdır. Kural: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`. Hukuki tavsiye değildir.

## Ret ve kapatma metinleri

| Kaçın | Bunun yerine (sen) | Bunun yerine (siz) |
|---|---|---|
| Hayır, gelişmek istemiyorum | Şimdi değil | Şimdi değil |
| Fırsatı kaçır | Ücretsiz devam et | Ücretsiz devam edin |
| Vazgeç ve her şeyi kaybet | Ücretsiz plana geç | Ücretsiz plana geçin |

## İptal ekranına giden metinler

Ödeme duvarında "istediğin zaman iptal et" diyorsan iptal gerçekten aynı kolaylıkta olmalı; iptal, üye olunan yoldan zor olamaz (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`; hukuki tavsiye değildir). İptal akışı ve elde tutma teklifleri için `pazarlama:abone-kaybi`.
