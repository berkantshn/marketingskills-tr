# Kriz Açıklaması Şablonları

@fyscleaning-jpg'nin katkısından (PR #381) uyarlanmıştır.

En sık gereken kriz açıklamalarının yapıları. Gerçek ayrıntılarla doldur; köşeli parantezi kalan hiçbir metin yayına çıkmaz. Hangisinin ne zaman kullanılacağı: [kriz-iletisimi.md](kriz-iletisimi.md).

Şablonlar **siz** ile yazıldı. İşletme bilgisi dosyasındaki **Marka sesi → Hitap** "sen" diyorsa tek tip "sen"e çevir; aynı metinde ikisini karıştırma. Saatleri "18.00" biçiminde ve gerekiyorsa "TSİ" ile yaz.

## İçindekiler
- Bekleme açıklaması
- Tam olay açıklaması
- Veri ihlali veya güvenlik olayı bildirimi
- Ürün kesintisi açıklaması
- Müşteri zararı veya özür açıklaması
- Fatura veya fiyat hatası açıklaması
- Şikâyet platformu cevabı
- Kamuya açık olay sonrası rapor

## Bekleme açıklaması

İlk 30-60 dakikada, olgular doğrulanmadan önce kullan.

```
[Belirli sorun: kesinti / X ile ilgili bildirimler / Y'de anlatılan olay]
konusunun farkındayız.

Konuyu inceliyoruz ve [belirli saat] itibarıyla ayrıntılı bilgi paylaşacağız.

[İsteğe bağlı: Bu arada [durum sayfası bağlantısı / geçici çözüm].]
```

Neden, kapsam veya kimin etkilendiği hakkında hiçbir şey söyleme. Bunlar doğrulandıktan sonra tam açıklamaya girer.

## Tam olay açıklaması

```
[Ne oldu, bir iki sade cümleyle.]

[Kim etkilendi. Somut olun: "X planındaki müşterilerimiz", "[tarihten]
önce kaydolan kullanıcılar", "[bölgedeki] tüm kullanıcılar".]

[Neyin doğrulandığı, neyin hâlâ incelendiği.]

[Şu anda ne yaptığımız.]

[Etkilenenlerin ne yapması gerektiği, varsa.]

[Bir sonraki güncellemeyi ne zaman paylaşacağımız.]

[Sorular için doğrudan iletişim kanalı.]
```

## Veri ihlali veya güvenlik olayı bildirimi

Göndermeden önce hukukçuya inceletin. Kişisel veri ihlallerinde Kişisel Verileri Koruma Kurulu'na ve etkilenen kişilere bildirim yükümlülüğü vardır; Kurul'a bildirimin süresi ve formu ile kişilere giden bildirimde bulunması gereken asgari bilgiler `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (Veri ihlali bildirimi) dosyasındadır (hukuki tavsiye değildir). Aşağıdaki şablon bu asgari bilgilere (ne zaman, hangi veriler, olası sonuçlar, alınan ve önerilen tedbirler, iletişim yolu) yer açar; kişiye ulaşılamıyorsa aynı bilgiler sitende yayımlanır. Sorumluluk ve özür cümlelerini yalnız hukukçu onayladıktan sonra bırakın. Bu ileti bilgilendirmedir; içine tanıtım veya kampanya eklemeyin.

```
Konu: [Şirket] hesabınızla ilgili önemli güvenlik bilgisi

Hesabınızı [etkileyen / etkilemiş olabilecek] bir güvenlik olayı hakkında
sizi bilgilendirmek istiyoruz.

Ne oldu: [Olay ne zaman gerçekleşti (kesin değilse tarih aralığı); nasıl,
ne zaman ve kim tarafından fark edildi (iç ekip, dışarıdan bir araştırmacı,
müşteri bildirimi).]

Hangi bilgiler etkilendi: [Tam olun; sağlık verisi gibi özel nitelikli
kişisel veriler etkilendiyse bunu ayrıca belirtin. Kapsam hâlâ doğrulanıyorsa:
"[X]'in etkilendiğini doğruladık. [Y]'nin etkilenip etkilenmediğini hâlâ
inceliyoruz; sonuç ne olursa olsun [tarih] itibarıyla sizi bilgilendireceğiz."]

Olası sonuçları: [Bu bilgilerle neler yapılabilir: ör. adınıza dolandırıcılık
amaçlı arama veya sahte e-posta gelebilir. Abartmadan ve küçümsemeden.]

Ne yaptık: [Kontrol adımları, ör. "Açığı kapattık, etkilenen erişim
bilgilerini yeniledik ve düzeltmeyi denetlemesi için bağımsız bir güvenlik
firmasıyla çalışıyoruz."]

Sizin yapmanız gerekenler: [Somut adımlar: şifrenizi değiştirin, iki adımlı
doğrulamayı açın, hesap hareketlerinizde [belirli işlemlere] dikkat edin.
Sizden şifre, kart bilgisi veya doğrulama kodu istemeyeceğimizi hatırlatın.]

Neyi değiştiriyoruz: [Tekrarını önleyecek süreç veya sistem değişikliği.]

Yaşattığımız endişe için özür dileriz. Sorularınız için [iletişim kanalı]
üzerinden bize ulaşabilirsiniz; [süre] içinde dönüş yapacağız.
```

## Ürün kesintisi açıklaması

**İlk duyuru (durum sayfası veya sabitlenmiş gönderi):**
```
[Belirli belirti, ör. "[özellikte] hata oranlarında artış" veya "hizmette
tam kesinti"] yaşıyoruz; [kapsam: tüm kullanıcılar / X bölgesindeki
kullanıcılar / Y planındaki kullanıcılar] etkileniyor.

İnceliyoruz, [saat] itibarıyla güncelleme paylaşacağız.
```

**Çözüm duyurusu:**
```
Sorun [saat] itibarıyla giderildi.

Kök neden: [Sade bir özet. Teknik ayrıntının tamamı olay sonrası raporda.]

Süre: [başlangıç] ile [bitiş] arası; [kapsam] etkilendi.

Ne değişiyor: [Belirli önleme adımı.]

Yaşanan aksaklık için özür dileriz. [Varsa: kredi ayrıntıları ve bunun talep
etmenize gerek kalmadan otomatik uygulanacağı.]
```

## Müşteri zararı veya özür açıklaması

Tek bir müşterinin kötü deneyimi kamuya yayıldığında. Önce müşteriye özelden ulaşın. Müşterinin görmediği veya ona söylediğinizle çelişen bir kamuya açık özür durumu kötüleştirir. Müşterinin adını kamuya açık metinde ancak kendisi paylaştıysa ve gerekiyorsa kullanın; sipariş, adres veya hesap bilgisi yazmayın.

```
[Müşterinin] [belirli durumla] ilgili yaşadıklarını gördük ve özür
dileriz. [Neyin yanlış gittiğini "eğer"siz, açıkça söyleyin.]

[Bu müşteri için durumu düzeltmek üzere ne yaptığımız.]

[Başkalarının başına gelmemesi için neyi değiştirdiğimiz. "Süreçlerimizi
gözden geçiriyoruz" değil, değişikliğin adı.]

[Müşteriye] doğrudan ulaştık; sorun çözülene kadar kendisiyle çalışmaya
devam edeceğiz.
```

## Fatura veya fiyat hatası açıklaması

Hâlihazırda yapılmakta olan düzeltmeyle başlayın. Etkilenen müşterilerin kendilerini bildirmesini istemeyin. Bu ileti bilgilendirmedir; içine indirim veya kampanya eklemeyin.

```
[Belirli sorun, ör. "[tarihler] arasında yıllık plandaki müşterilerimizden
fazla ücret alınmasına"] yol açan bir hata tespit ettik; [sayı veya oran]
müşterimiz etkilendi.

[İadeleri yaptık / krediyi tanımladık / fatura hesaplamasını düzelttik].
Sizin bir şey yapmanıza gerek yok. [İade / kredi] [tarih] itibarıyla
hesabınıza yansıyacak. O tarihe kadar görmezseniz [kanal] üzerinden bize
ulaşın.

Bu, [kısa ve dürüst kök neden, ör. "fatura sistemimizi taşırken yaşanan bir
hata"] nedeniyle oldu. Hatayı düzelttik ve müşterilere ulaşmadan yakalamak
için [belirli önlem] ekledik.

Yaşattığımız sıkıntı için özür dileriz; anlayışınız için teşekkür ederiz.
```

İade yöntemi ve süresi tüketici mevzuatına uygun olmalı (`references/tuketici-ve-abonelik.md`).

## Şikâyet platformu cevabı

Şikayetvar, Google Yorumları veya pazaryeri yorumu gibi herkese açık bir şikâyete ilk cevap. Kısa tut, kişisel bilgi yazma, özel kanala davet et. Yorum cevaplarının ayrıntılı kuralları: `pazarlama:tavsiye-programi`.

```
Merhaba [kullanıcının görünen adı],

Yaşadığınız [kısa sorun tanımı] için özür dileriz. Konuyu incelemek ve
çözmek için [özel kanal: destek e-postası / mesaj / telefon] üzerinden size
ulaştık. [Ekip veya kişi] bugün içinde sizinle iletişime geçecek.

[Marka adı] Müşteri Deneyimi
```

Çözüldükten sonra kısa bir kapanış cevabı yazılabilir ("Konuyu [müşteriyle] birlikte çözdük; geri bildiriminiz için teşekkür ederiz."). Müşteriyi şikâyeti kaldırmaya zorlama veya karşılığında bir şey teklif etme.

## Kamuya açık olay sonrası rapor

3. ve 4. kademe olaylar için; kriz çözülüp kök neden doğrulandıktan sonra yayımlanır.

```
# [Olayın adı]: Olay sonrası rapor

Özet: [2-3 cümle: ne oldu, etkisi, süresi.]

Zaman çizelgesi:
- [Saat]: [Olay, ör. sorun ortaya çıktı, ilk bildirimler, iç tırmandırma,
  düzeltme yayına alındı, tamamen çözüldü]

Kök neden: [Belirli teknik veya süreç nedeni. "Bir yapılandırma sorunu"
gibi belirsiz ifadelerden kaçının.]

Etki: [Kim ve ne etkilendi, kapsam, süre.]

Neyi değiştiriyoruz:
1. [Belirli, doğrulanabilir değişiklik, ör. "başarısız yayına almalarda
   otomatik geri dönüş ekledik"]
2. [Belirli, doğrulanabilir değişiklik]

İyi giden: [İsteğe bağlı. Ör. hızlı tespit, net iç iletişim.]

Farklı yapacaklarımız: [Teknik nedenin ötesinde, cevap sürecindeki dürüst
eksikler.]
```

Belirsiz taahhütler ("daha iyisini yapacağız") unutulur. Somut ve kontrol edilebilir taahhütler güveni yeniden kurar. Raporda tedarikçi veya iş ortağı adı vermeden önce hukukçuya danış; başkaları hakkında beyan riski için [kriz-iletisimi.md](kriz-iletisimi.md).
