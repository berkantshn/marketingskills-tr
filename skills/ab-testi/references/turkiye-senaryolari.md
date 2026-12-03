# Türkiye'den Örnek Test Senaryoları

Türk e-ticaret, SaaS ve mobil uygulama işletmeleri için hesaplanmış test tasarımları. Tüm işletmeler, trafik rakamları ve fiyatlar **kurgusaldır**; gerçek vaka değildir. Kendi rakamlarını koyup aynı hesabı yap.

Ortak varsayımlar: α = 0,05 (iki yönlü), %80 güç, iki kol, 50/50 dağılım, iki oran testi (gelir örneğinde ortalama formülü). Örneklemler yukarı yuvarlanmış tam değerdir; formüller [orneklem-rehberi.md](orneklem-rehberi.md)'de. Günlük rakamlar, ölçüm çerez onayına bağlıysa **onay veren** kişilerdir.

Test fikirlerinin kendisi (neyi değiştirmeli) `pazarlama:donusum-optimizasyonu`'nda; bu dosya testin nasıl kurulacağını ve trafiğin yetip yetmeyeceğini gösterir.

## İçindekiler
- Taksit gösterimi (e-ticaret ürün sayfası)
- Ücretsiz kargo eşiği (e-ticaret, gelir metriği)
- Ödeme sayfası (e-ticaret, tetiklenmiş analiz)
- Türkçe başlık ve değer önerisi (SaaS açılış sayfası)
- Mobil uygulama (ilk kullanım ve mağaza sayfası)
- Başka skill'lere giden testler

---

## Taksit gösterimi (e-ticaret ürün sayfası)

**İşletme:** Küçük ev aletleri satan bir site. Ürün sayfalarını günde 1.200 kişi görüyor, sipariş oranı %2. Taksit bilgisi şu anda yalnız ödeme adımında görünüyor.

**Hipotez:** Müşteri mesajlarında "taksit var mı" sorusu sık geçiyor. Fiyatın hemen altına taksit sayısı ve tutarını (toplam fiyatla birlikte) eklemek, mobil ziyaretçilerde siparişi göreli en az %20 artırır.

**Tasarım:**
- Birincil metrik: ürün sayfasını görenlerin sipariş oranı
- İkincil: sepete ekleme oranı, taksitli sipariş payı
- Korkuluk: ortalama sipariş tutarı, taksit komisyonu sonrası sipariş başına net katkı, iade ve iptal oranı

**Hesap:** %2 → %2,4 için kol başına 21.109 kişi. 2 × 21.109 / 1.200 = 35,2 → **36 gün**. Yüksek etkili bir test için kabul edilebilir, ama Efsane Cuma veya bayram dönemine denk getirme.

**Daha kısa yol:** Birincil metriği sepete ekleme yap (mevcut oran daha yüksek olduğu için örneklem küçülür); siparişi korkuluk olarak izle.

**Dikkat:** Gösterilen taksit seçenekleri ödeme altyapının (iyzico, PayTR vb.) ve kartın gerçekten sunduğu seçeneklerle aynı olmalı; "vade farksız" gibi bir ifade yalnız doğruysa kullanılır. Taksit tutarı gösterilen tanıtımlarda toplam fiyat ve taksit sayısı da okunur biçimde yer alır: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir). Taksit tablosunun tasarımı için `pazarlama:donusum-optimizasyonu`.

---

## Ücretsiz kargo eşiği (e-ticaret, gelir metriği)

**İşletme:** Kozmetik satan bir site. Sipariş oranı %2, ortalama sipariş tutarı 800 TL, sipariş tutarlarının standart sapması 600 TL (geçmiş siparişlerden; Kasım 2026 itibarıyla örnek rakamlar).

**Soru:** Eşiği değiştirmek siparişi artırır mı, yoksa yalnız kargo maliyetini mi büyütür? Bunu dönüşüm oranı yanıtlamaz; birincil metrik **ziyaretçi başına brüt kâr** (veya en azından ziyaretçi başına gelir) olmalı.

**Hesap (ziyaretçi başına gelir, göreli %10 artış):**
- Ziyaretçi başına gelir ortalaması: 0,02 × 800 = 16 TL
- Varyans: 0,02 × (600² + 800²) − 16² = 20.000 − 256 = 19.744 → standart sapma ≈ 140,5 TL
- Yakalanacak fark: 16 TL'nin %10'u = 1,6 TL
- Kol başına: 2 × 7,85 × 19.744 / 1,6² ≈ **121.069 kişi**
- Karşılaştırma: aynı sitede siparişi göreli %10 artırmak (%2 → %2,2) için kol başına 80.682 kişi yeter. Gelir metriği aynı göreli artış için yaklaşık 1,5 kat örneklem istiyor.

(Hesap, ziyaretçi başına en fazla bir sipariş varsayar. Gerçek σ'yı kendi ziyaretçi başına gelir verinden ölç.)

**Sonuç:** Günde birkaç bin ziyaretçinin altındaki bir sitede eşik testi pratik değildir.

**Daha güvenli ve uygulanabilir yollar:**
- **Eşiği değil sunumunu test et:** Mevcut eşik herkes için aynı kalır; "Ücretsiz kargoya 150 TL kaldı" ilerleme çubuğu, eşiğe yakın ürün önerisi gibi sunumlar test edilir.
- **Yeni eşiği herkese uygula, önce/sonra karşılaştır:** Aynı uzunluktaki önceki dönemle ve geçen yılın aynı dönemiyle; kampanya ve reklam bütçesi değişikliklerini not et. Sonuç yön gösterir.
- **Önce marj hesabı:** Eşik değişikliğinin kâra etkisini ortalama sepet ve kargo maliyetiyle masada hesapla (`pazarlama:fiyatlandirma`).

**Dikkat:** Aynı anda farklı ziyaretçilere farklı kargo eşiği göstermek, müşterinin ödediği tutarı değiştirir. Ana `SKILL.md` → Fiyat testleri bölümündeki temkin burada da geçerlidir (`pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`, `references/reklam-ve-etkileyici.md`; hukuki tavsiye değildir).

---

## Ödeme sayfası (e-ticaret, tetiklenmiş analiz)

**İşletme:** Giyim satan bir site. Günde 150 kişi ödeme adımına geçiyor, bunların %45'i siparişi tamamlıyor. Mobilde ödeme yöntemleri açılır menünün içinde; kapıda ödeme seçeneği gözden kaçıyor.

**Hipotez:** Ödeme yöntemlerini açık liste olarak göstermek, ödeme adımına gelenlerde tamamlamayı göreli en az %10 artırır.

**Tasarım:**
- Analiz yalnız ödeme adımına gelenlerle yapılır (tetiklenmiş analiz); tüm site ziyaretçileri dâhil edilirse sinyal gürültüde kaybolur.
- Birincil: ödeme adımına gelenlerin siparişi tamamlama oranı
- İkincil: ödeme yöntemi dağılımı (kart, taksit, havale/EFT, kapıda ödeme)
- Korkuluk: kapıda ödemede teslim alınmayan sipariş oranı, ortalama sipariş tutarı, iade oranı

**Hesap:** %45 → %49,5 için kol başına 1.931 kişi. 2 × 1.931 / 150 = 25,7 → **26 gün**. Mevcut oran yüksek olduğu için düşük trafikte bile yapılabilir bir test.

**Dikkat:** Teslim alınmayan kapıda ödeme siparişleri haftalar sonra belli olur; korkuluk sonucunu test bittikten sonra da izle. Ön bilgilendirme formu, mesafeli satış sözleşmesi onayı ve aydınlatma metni test edilerek kaldırılamaz; yalnız sunumu sadeleştirilebilir (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`; hukuki tavsiye değildir). Ödeme sayfasının parçaları için `pazarlama:donusum-optimizasyonu`.

---

## Türkçe başlık ve değer önerisi (SaaS açılış sayfası)

**İşletme:** Kuaför ve güzellik salonları için randevu yazılımı. Google Ads'ten gelen açılış sayfasını günde 600 kişi görüyor, ücretsiz deneme başlatma oranı %4.

**Varyantlar:**
- A (kontrol): "Randevularını tek ekrandan yönet"
- B: "Gelmeyen müşteri için SMS hatırlatması otomatik gitsin"

İki başlık farklı bir acıyı öne çıkarıyor (düzen ile kaçırılan randevu). Böyle açı değişiklikleri büyük etki yaratabilir; aynı mesajda birkaç kelimeyi değiştirmenin etkisi çoğu zaman bu trafikle ölçülemeyecek kadar küçüktür.

**Hesap:**

| Yakalanacak artış | Kol başına | Süre (günde 600) |
|---|---|---|
| Göreli %25 (%4 → %5) | 6.745 | 2 × 6.745 / 600 = 22,5 → 23 gün |
| Göreli %50 (%4 → %6) | 1.863 | 2 × 1.863 / 600 = 6,2 → 7 gün, ama B2B için en az iki tam hafta çalıştır |

**Sen mi, siz mi?** Yalnız hitabı değiştiren bir test büyük olasılıkla küçük bir etki yaratır ve bu trafikle ayırt edilemez. Hitabı test yerine marka sesine göre seç (işletme bilgisi dosyası → **Marka sesi** → Hitap) ve sayfa boyunca tutarlı kullan.

**Tasarım notları:**
- Birincil: deneme başlatma oranı
- Korkuluk: denemeden sonra ilk randevunun oluşturulması (aktivasyon); merak tıklamalarını artıran bir başlık deneme sayısını artırıp aktivasyonu düşürebilir
- Test süresince reklam grupları, bütçe ve hedefleme sabit kalır; reklam metniyle başlığın uyumu için `pazarlama:reklam-yonetimi`
- Varyant metinleri için `pazarlama:metin-yazarligi`; kayıt formu için `pazarlama:kayit-akisi`

---

## Mobil uygulama (ilk kullanım ve mağaza sayfası)

**İşletme:** Günde 300 yeni kurulum alan bir bütçe takip uygulaması. Yeni kullanıcıların %40'ı ilk kullanım adımlarını tamamlıyor.

**Uygulama içi test:** İlk kullanımı üç ekrandan bire indirmek, tamamlamayı göreli %10 artırır mı?
- %40 → %44 için kol başına 2.389 kullanıcı. 2 × 2.389 / 300 = 15,9 → **16 gün**.
- Korkuluk: 7. gün elde tutma, ilk ay abonelik başlatma. Tamamlama artıp elde tutma düşüyorsa kazanan sayma.
- Araç: [Firebase A/B Testing](https://firebase.google.com/docs/ab-testing) (İngilizce) Remote Config ile uygulama içi değişiklikleri test eder; bildirim metni testleri için de kullanılabilir. İYS, yalnız push gönderilen alıcıların bugünkü uygulamada İYS'ye bildirilmesini gerekli görmüyor; ama push ile yapılan tanıtımın önceden onay isteyip istemediği hâlâ açık. Güvenli yol: işletim sistemi izninin yanında tanıtım bildirimleri için ayrı, işaretsiz bir tercih: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 3 ve `references/teyit-gerekenler.md` (hukuki tavsiye değildir).
- İlk kullanım tasarımı için `pazarlama:ilk-kullanim`; abonelik ekranı için `pazarlama:odeme-duvari`.

**Mağaza sayfası testi:** Google Play mağaza girişi deneyleri, simge, öne çıkan grafik ve ekran görüntülerini; yerelleştirilmiş deneylerde ayrıca açıklamaları test etmeye izin verir. Türkçe mağaza girişini kendi yerelleştirilmiş deneyinde test edebilirsin. Aynı anda çalışabilecek deney sayısı ve diğer sınırlar için [Play Console yardım sayfası](https://support.google.com/googleplay/android-developer/answer/6227309) (İngilizce). App Store ürün sayfası optimizasyonu ve mağaza testlerinin yorumu için `pazarlama:uygulama-magazasi`.

---

## Başka skill'lere giden testler

| Test | Tasarım ve fikirler | Bu skill'den alınacak |
|---|---|---|
| E-posta konu satırı, gönderim zamanı | `pazarlama:eposta-akislari` | Örneklem hesabı, birincil metrik olarak açılma yerine tıklama veya dönüşüm |
| Reklam kreatifi (Meta, Google, TikTok) | `pazarlama:reklam-kreatifi` | Platformun bölünmüş test aracı yoksa sonucu yön gösteren diye etiketlemek |
| Abonelik ve uygulama içi satın alma ekranı | `pazarlama:odeme-duvari` | Ziyaretçi başına gelir, iade ve churn ile birlikte karar vermek |
| Fiyat ve paket | `pazarlama:fiyatlandirma` | Ana `SKILL.md` → Fiyat testleri |
| Psikolojik ilkelere dayanan hipotezler | `pazarlama:pazarlama-psikolojisi` | Hipotez çerçevesi ve birincil metrik |
| Açılır pencereler | `pazarlama:acilir-pencereler` | Mobil ve masaüstünü ayrı okumak, çerez bandıyla çakışmayı kontrol etmek |
