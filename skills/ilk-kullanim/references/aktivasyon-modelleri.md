# Aktivasyon Modelleri

Aktivasyon modeli, kullanıcının ödeme yapmadan önce değeri *nasıl* yaşayacağıdır. Kayıt sayısını, dönüşümü ve bütün ilk kullanım yolunu belirler. Akışı tasarlamadan önce modeli seç.

Fiyat, paket ve deneme süresi kararlarının kendisi için `pazarlama:fiyatlandirma`; ödeme isteğinin ekranı için `pazarlama:odeme-duvari`.

## Beş aktivasyon modeli

### 1. Freemium
Süresi dolmayan ücretsiz bir plan; daha fazla kapasite veya özellik için ücretli planlar.

- En uygun olduğu durum: Ücretsiz plan gerçek değer veriyor *ve* kullanıcıyı yükseltmeye götüren sınırlara doğal olarak çarpıyorsa.
- Risk: Çok şey verirsen kullanıcının ödemeye hiç ihtiyacı kalmaz (aşağıdaki Evernote örneği).

### 2. Ücretsiz deneme
Belirli bir süre tam (veya tama yakın) erişim: **3, 7, 14 veya 30 gün**.

- Kısa deneme aciliyet yaratır ve değere daha hızlı ulaşmayı zorlar; uzun deneme, kurulumu uzun süren karmaşık ürünlere uyar.
- **Kart istemek test edilecek bir ödünleşimdir:** Kayda sürtünme ekler ve denemeye kimin girdiğini değiştirebilir. Kart verenler arasında denemeden ücretliye geçişin yüksek olması, aynı trafikten tek başına daha çok ödeyen müşteri geldiği anlamına gelmez.
- [ChartMogul'un 2026 raporu](https://chartmogul.com/reports/saas-conversion-report-2/) (İngilizce, 200 B2B ürün, küresel veri): Kart isteyen denemeler ~%30 oranında ücretliye dönüyor; bu, kart istemeyenlerin 5 katından fazla. Bu bir gözlemdir ve daha az kayıt üzerinden gelir; bu yüzden kararı denemeden ücretliye değil, ziyaretçiden ücretliye dönüşüme göre ver.
- Aynı dönüşüm süresi ve aynı uygun trafik için ziyaretçi→deneme × deneme→ücretli = ziyaretçi→ücretli hesabını karşılaştır. Ziyaretçi başına net katkıyı, iadeleri, erken churn'ü (abone kaybı) ve destek maliyetini de kat. Örneğin %10 kayıt × %10 deneme dönüşümü = %1 ziyaretçiden ücretliye; %3 kayıt × %25 deneme dönüşümü = %0,75, deneme dönüşümü daha yüksek olduğu halde. Bunlar açıklama amaçlı rakamlardır.
- Mümkünse uygun ziyaretçileri, koşulları açıkça yazılmış deneme seçenekleri arasında rastgele böl ve izlemenin tamamlanmasını bekle. Kapıyı bütün huniye ve elde tutulan müşterinin ekonomisine göre seç.

**Türkiye'de kartlı denemede dikkat edilecekler:**
- Web'den kart alıyorsan kart saklama ve tekrarlayan tahsilat için ödeme altyapısının (iyzico, PayTR, Param gibi) abonelik veya kart saklama ürününü kullan. 3D Secure doğrulaması (bankanın SMS şifresi) kayda bir adım ekler; bu adımdaki terki ayrıca ölç.
- Kart bilgisi alıp süre sonunda kendiliğinden ücretli aboneliğe geçiren bir kurguya "ücretsiz deneme" demek Reklam Kurulu kararlarında yanıltıcı bulundu: "deneme" sözü, ödeme bilgisi vermeden kullanma ve sürenin kendiliğinden bitmesi beklentisi doğurur. Bu kurguyu "deneme" sözü kullanmadan, aboneliğin baştan başladığını, ücretsiz dönemin bitişini, sonrasında çekilecek tutarı ve iptal yolunu açıkça yazarak sun; plan seçimini önceden işaretli getirme. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 12 ve `references/reklam-ve-etkileyici.md`. Hukuki tavsiye değildir.
- Mobil uygulamada deneme ve abonelik mağazanın faturalandırmasıyla yürür; ekrandaki zorunlu bilgiler için `pazarlama:odeme-duvari`.

### 3. Ücretli deneme
Düşük ücretli bir giriş; orijinal paketteki tipik örnek, aylık fiyatın küçük bir kısmına **7 günlük** erişimdir.

- Sadece bakıp geçenleri eler, tam fiyata göre giriş eşiğini düşürür.
- İki tarafa da ciddiyet sinyali verir ve ödeme bilgisini önceden toplar.
- Türkiye'de düşük tutarlı ilk tahsilat da 3D Secure adımından geçer; bu sürtünmeyi hesaba kat.

### 4. Para iade garantisi
Tam fiyat peşin alınır, soru sorulmadan iade edilen bir süre tanınır.

- Hiçbir şeyi ücretsiz vermeden satın alma riskini kaldırır.
- Ürün, iade süresi dolmadan değer gösterebiliyorsa işe yarar.
- Kanundan gelen cayma hakkını kendi "iade garantin" gibi sunma; yasal hak, işletmeye özel bir avantaj olarak gösterilemez. Dijital hizmetlerde cayma hakkının istisnaları da vardır. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` ve `references/reklam-ve-etkileyici.md`. Hukuki tavsiye değildir.

### 5. Görüşmeli başlangıç
Erişimin önünde bir insan görüşmesi vardır (demo, görüşme veya birlikte kurulum); orijinal paketin örneği **Superhuman** modeli.

- Kullanıcının değere ulaşmasını bir insanın garanti ettiği yüksek temaslı, yüksek fiyatlı veya karmaşık ürünlere uyar.
- Ucuza ölçeklenmez, ama iyi yapıldığında iyi dönüştürür ve iyi elde tutar.
- Türkiye'de KOBİ'lere satan B2B yazılımlarda kurulum görüşmesi sık beklenen bir adımdır; görüşmeyi telefon veya görüntülü yapıp sonrasında WhatsApp üzerinden destek vermek yaygın bir kurgudur.

## Model-pazar uyumu

**Model-pazar uyumu (Brian Balfour): "Modelini pazarın belirler."**

Aktivasyon modelini serbestçe seçemezsin; pazarın senin yerine seçer. Fiyat düzeyi, alıcının bilgi düzeyi, satış karmaşıklığı, değere ulaşma süresi ve rakiplerin alışkanlıkları neyin işe yarayacağını sınırlar. Aylık küçük bir ücretle kendi kendine kurulan bir araç ile yıllık sözleşmeli kurumsal bir platform aynı modeli kullanamaz. İçindeki ilk kullanımı iyileştirmeden önce modeli pazara uydur.

## Evernote ve Notion örneği

Ne kadar ücretsiz verileceğine dair iki ders:

- **Evernote: ücretsiz çok şey verdi.** Ücretsiz plan o kadar cömertti ki kullanıcıların çoğunun yükseltmeye hiç ihtiyacı olmadı. Ücretsiz plan bir kapı değil, varış noktası oldu. Kullanıcı arttı, gelir aynı hızda artmadı.
- **Notion: önce bağla, sonra sınırla.** Kullanıcıya gerçek değeri yaşattı, sonra anlamlı sınırlara (blok, üye, özellik) çarptırdı; bunlar ödemek için doğal ve iyi zamanlanmış bir sebep yarattı.

İlke: **Ücretsiz deneyim bağlamalı, doyurmamalı.** Ürünü kanıtlayacak ve alışkanlığı kuracak kadar değer ver; ama sınırları, değerin devamı yükseltmeyi gerektirecek biçimde kur.

## Seçim

1. Tercihinden değil, pazarından başla (model-pazar uyumu).
2. Kart isteyip istememeyi bilinçli karara bağla: potansiyel müşteri sayısı mı, kalitesi mi.
3. Ücretsiz planı veya denemeyi önce bağlayıp sonra sınırlayacak biçimde tasarla; asla tamamen doyurma.
4. Model ne olursa olsun, içindeki ilk kullanım yine değere giden en kısa yola ihtiyaç duyar (bkz. [en-kisa-deger-yolu.md](en-kisa-deger-yolu.md)).
