# Açılır Pencere Deney Fikirleri

Pencere, bant ve yandan kayan panel için test edilecek fikirler. Her deneyde tek bir şeyi değiştir, mobil ve masaüstünü ayrı oku. Testin tasarımı, örneklem büyüklüğü ve süresi için `pazarlama:ab-testi`.

Deneyler şu sınırları aşmaz:

- Çerez bandında "Reddet" ile "Kabul et" dengesi deney alanı değildir.
- Ticari ileti onay kutusu her varyantta ayrı ve boş başlar.
- Sayaç ve "son fırsat" varyantları yalnız gerçek bir bitiş tarihi varsa denenir.

Bu sınırların kaynağı: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, `references/iys-ticari-ileti.md`, `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir).

---

## Yerleşim ve biçim deneyleri

**Bant varyasyonları**
- Sayfanın en üstünde bant mı, menünün altında bant mı
- Sabit (sticky) bant mı, akışla kayan bant mı
- Tam genişlik mi, içerik genişliğinde mi
- Ücretsiz kargo eşiği bandı: sabit metin mi, sepet tutarına göre "X TL daha ekle, kargo ücretsiz" mi
- Gerçek bitiş tarihi olan kampanyada sayaçlı bant mı, sayaçsız mı

**Pencere biçimleri**
- Ortada modal mı, köşeden kayan panel mi
- Küçük modal mı, mobilde alttan panel mi (mobilde tam ekran önerilmez)
- Alt bant mı, köşe penceresi mi
- Üstte duyuru mu, altta kayan panel mi

**Konum**
- Masaüstü ve mobilde pencere boyutları
- Yandan kayan panelde sol köşe mi, sağ köşe mi (WhatsApp ve canlı destek düğmesiyle çakışmayı da kontrol et)
- İçeriği kapatmadan görünürlük

---

## Tetikleyici deneyleri

**Zamanlama**
- Çıkış niyeti mi, 30 saniye mi, %50 kaydırma mı
- En iyi bekleme süresi (10 sn, 30 sn, 60 sn)
- Kaydırma derinliği (%25, %50, %75)
- Sayfa sayısı (X sayfa gezildikten sonra)

**Davranış**
- Satın alma niyeti tahminine göre gösterme
- Belirli sayfa ziyaretlerine göre (fiyat sayfası, aynı ürüne tekrar gelme)
- Geri dönen ve yeni ziyaretçiye ayrı hedefleme
- Trafik kaynağına göre (reklam, organik, Instagram uygulama içi tarayıcısı)

**Tıklama**
- Lead magnet için tıklamayla açılan pencere
- Düğmeyle mi, metin bağlantısıyla mı açılan
- İçerik içi tetikleyici mi, kenar çubuğu tetikleyicisi mi

---

## Mesaj ve içerik deneyleri

**Başlık ve metin**
- Dikkat çeken mi, bilgi veren mi
- "Kampanya" mesajı mı, "Yeni özellik" mesajı mı
- Aciliyet odaklı (yalnız gerçek tarih varsa) mı, değer odaklı mı
- Başlık uzunluğu ve somutluğu
- İndirim mi, ücretsiz kargo mu, içerik mi (aynı kitlede)

**Düğme**
- Düğme metni (birinci şahıs mı, emir kipi mi)
- Kontrast için düğme rengi
- Birincil + ikincil düğme mi, tek düğme mi
- Vazgeçme metni (samimi mi, nötr mü; suçluluk aşılayan metin denenmez)

**Görsel içerik**
- Görselli mi, görselsiz mi
- Ürün önizlemesi mi, genel görsel mi
- Pencerede sosyal kanıt (gerçek ve kanıtlanabilir sayı veya yorumla)
- Gerçek bitiş tarihi olan kampanyada sayaç

**Toplama adımı**
- Tek adım (e-posta) mı, iki adım (önce e-posta, sonra telefon) mı
- İndirim kodunu ekranda mı göstermek, ekranda + e-postada mı

---

## Kişiselleştirme deneyleri

**Dinamik içerik**
- Ziyaretçi verisine göre pencere (yalnız rıza verilen veriyle)
- Sektöre özel içerik (B2B)
- Gezilen sayfalara göre içerik (kategoriye göre teklif)
- Aşamalı profilleme (zamanla biraz daha fazla bilgi isteme)

Ziyaretçiye davranışına veya başka kişisel verisine göre farklı indirim oranı göstermek kişiselleştirilmiş fiyattır ve bunun belirtilmesi gerekir; Reklam Kurulu seçilmiş müşterilere bu bilgiyi vermeden özel indirim sunan bir kampanyayı cezalandırdı. Herkese aynı uygulanan, belirli bir kişi veya grubu hedeflemeyen genel indirim bu kurala girmez: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` bölüm 8, `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir).

**Kitle hedefleme**
- Yeni ve geri dönen ziyaretçi mesajı
- Trafik kaynağına göre ayırma
- İlgi düzeyine göre hedefleme
- Zaten abone olan veya satın alanları hariç tutma

---

## Sıklık ve kural deneyleri

- Sıklık sınırı (oturumda bir kez mi, haftada bir kez mi)
- Kapatmadan sonra bekleme süresi
- Farklı kapatma davranışları (dışına tıklama, kaydırınca küçülme)
- Birkaç ziyarette kademeli teklif (aynı kişiye her seferinde büyüyen indirim, ziyaretçiyi beklemeye alıştırabilir; dikkatli kullan)

---

## Sonucu okurken

- Pencere dönüşümünü tek başına başarı sayma: kodun siparişte kullanılma oranına, listeden çıkışa ve ortalama sepet tutarına da bak.
- Çıkma oranı (bounce) ve sayfada kalma süresi pencere yüzünden kötüleştiyse kazanç sahte olabilir.
- Kampanya dönemlerinde (Efsane Cuma, 11.11, bayramlar) alınan sonuç normal haftalara genellenmez.
