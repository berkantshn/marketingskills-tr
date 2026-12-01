# ABD'de yaygın, Türkiye'de riskli taktikler (bilgi notu)

Bu dosya, orijinal pakette önerilen ve ABD'deki soğuk erişim pratiğinde yaygın olan üç taktiği **tanıman** için var; uygulaman için değil. Bu uyarlamada üçü de önerilmez. Bir ajans, araç satıcısı veya yabancı bir eğitim bunları önerirse neyle karşılaştığını bil ve neden riskli olduğunu karşı tarafa anlatabil.

> Bu bilgiler hukuki tavsiye değildir; uygulamadan önce bir hukukçuya danış.

## 1. "Şirket içi yazışma kamuflajı" konu satırı

**Orijinal paket ne diyor:** Konu satırı bir satıcıdan değil bir iş arkadaşından gelmiş gibi görünmeli; "q2 tahmini", "işe alım", "ikinci sayfa" gibi kısa, küçük harfli, iç yazışmayı andıran konular açılma oranını iki katına çıkarır (orijinal paketin aktardığına göre, Gong verisi). Bazı uygulayıcılar bunu sahte "Ynt:" / "İlt:" ekleriyle ya da var olmayan bir toplantıya atıfla daha ileri götürür.

**Türkiye'de neden riskli:**
- Ticari elektronik iletide gönderenin kimliği ve iletinin ticari niteliği açık olmalıdır; nitelik içerikten anlaşılmıyorsa e-postada konu satırında belirtilmesi gerekir (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`). Alıcıyı iletinin bir iş arkadaşından veya süren bir yazışmadan geldiğine inandırmak bu kuralla çatışır.
- Aldatıcı ifade reklam mevzuatı açısından da sorun yaratabilir (`references/reklam-ve-etkileyici.md`).
- Alıcı aldatıldığını anladığında güven kaybolur, şikâyet ve spam işaretleme artar; bu da teslim edilebilirliği bozar.

**Yerine ne yap:** Kısa ve sade ama **dürüst** konu satırı: konu, e-postanın gerçek konusunu söylesin. Örnekler ve kurallar: [konu-satirlari.md](konu-satirlari.md).

## 2. Var olmayan kişiler adına posta kutuları

**Orijinal paket ne diyor:** Gönderim için alınan yan alan adlarının her birinde 2-3 posta kutusu açılır ve her biri ad, fotoğraf ve imzayla "gerçek görünen bir kişi" olur. Uygulamada bu, ekipte olmayan kişiler uydurulup toplu gönderimin onların adına yapılması anlamına gelebiliyor.

**Türkiye'de neden riskli:**
- Ticari iletide gönderenin kim olduğu (tacir için ticaret unvanı ve MERSİS numarası) açıkça belli olmalıdır (`references/iys-ticari-ileti.md`). Uydurma bir kişi adı, gönderenin kimliğini bulanıklaştırır.
- Alıcı "Ayşe Hanım"la yazıştığını sanıp sonra böyle birinin olmadığını öğrenirse, şirketin itibarı zarar görür; B2B satışta bu, anlaşmayı tek başına bitirebilir.
- Posta sağlayıcılarının kullanım koşulları ve kötüye kullanım politikaları da risk taşır; kutular askıya alınabilir.

**Yerine ne yap:** Her posta kutusu ekipteki **gerçek bir kişiye** ait olsun, adı ve imzası gerçek olsun. Altyapı kurulumu: [teslim-edilebilirlik.md](teslim-edilebilirlik.md).

## 3. LinkedIn otomasyonunda tespitten kaçma

**Orijinal paket ne diyor:** Otomasyon kullanılacaksa, her hesap için ayrı "ev bağlantısı" IP adresi (residential IP) sunan araçlar tercih edilsin. Bu, otomatik trafiğin sıradan bir ev internetinden geliyormuş gibi görünmesini ve LinkedIn'in otomasyonu tespit etmesinin zorlaşmasını sağlar.

**Türkiye'de neden riskli:**
- LinkedIn Kullanıcı Sözleşmesi bot ve izinsiz otomasyonu açıkça yasaklar (ayrıntı ve kaynak: [linkedin-erisimi.md](linkedin-erisimi.md)). Tespitten kaçmak bu yasağı ortadan kaldırmaz, yalnız ihlali gizler.
- Tespit edildiğinde hesap kısıtlanır veya kapatılır. Çoğu kişi için LinkedIn hesabı yılların ağı ve profesyonel itibarıdır; kaybı geri alınamayabilir.
- Otomasyonla toplanan profil verisinin saklanması ve yurt dışındaki bir araca aktarılması KVKK sorularını da doğurur (`references/kvkk.md`, [ticari-ileti-ve-kvkk.md](ticari-ileti-ve-kvkk.md)).

**Yerine ne yap:** Elle veya destekli çalış (görevleri bir insanın yaptığı, aracın yalnız sıraya koyduğu düzen). Karar tablosu: [linkedin-erisimi.md](linkedin-erisimi.md) → "Otomasyon kararı".

## Ortak ilke

Soğuk erişimde amaç, alıcının "bu kim, ne istiyor?" sorusuna ilk bakışta dürüst bir cevap vermek. Açılma oranını aldatmayla artıran her taktik, kısa vadede rakam kazandırıp uzun vadede alan adını, hesabı ve itibarı kaybettirir; Türkiye'de buna bir de mevzuat riski eklenir.
