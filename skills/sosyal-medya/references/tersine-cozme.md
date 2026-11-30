# Viral İçeriği Tersine Çözmek

Neyin işe yaradığını tahmin etmek yerine nişindeki en iyi performans gösteren içeriği sistemli biçimde incele ve kanıtlanmış kalıpları çıkar. **Tersine çözme** (reverse engineering), bitmiş bir işi parçalarına ayırıp nasıl yapıldığını anlamaktır; burada amaç kalıbı öğrenmek, içeriği kopyalamak değil.

Kapsam: Bu dosya üreticilerin ve hesapların **sosyal medya gönderilerindeki** kalıplara bakar. Bir rakibin kim olduğunu, konumlandırmasını ve fiyatını çıkarmak için `pazarlama:rakip-profili`; bir şirketin bütün kanallardaki büyüme hamlelerini, huni ve içerik stratejisini okumak için `pazarlama:rakip-buyume-analizi` (henüz yayımlanmadıysa orijinal paketteki `reverse-engineer-marketing`).

## İçindekiler
- Altı adımlı çerçeve (Niş, Toplama, Analiz, Oyun kitabı, Ses, Dönüşüm)
- Formül
- Kontrol listesi

---

## Altı adımlı çerçeve

### 1. Niş: En iyi üreticileri bul

Alanında sürekli yüksek etkileşim alan 10-20 üretici veya hesap belirle. Türkçe kitleye yazıyorsan çoğunluğu Türkçe hesaplardan seç; global kalıplar için birkaç yabancı hesap ekle.

**Seçim ölçütleri:**
- Düzenli paylaşım (haftada 3 veya daha fazla)
- Takipçi sayısına göre yüksek etkileşim oranı
- Hedef pazarınla kitle örtüşmesi
- Yerleşik ve yükselen üreticilerin karışımı

**Nerede bulunur:**
- LinkedIn: sektör anahtar kelimeleriyle ara, "Diğer görüntülenenler" listesine bak
- X: hedef kitlenin kimi takip ettiğine ve kiminle etkileşime girdiğine bak
- Instagram, TikTok ve YouTube: kategori aramaları, hashtag sayfaları, "[ürün] inceleme" videoları
- SparkToro, Followerwonk gibi araçlar veya elle araştırma (orijinal pakete göre; Türkçe kitlede sonuçları temkinle kullan)
- Sektör bültenlerinde ve podcast'lerde kimlerin öne çıktığına bak

### 2. Toplama: Gönderileri ölçekli topla

Belirlediğin üreticilerden analiz için 500-1.000+ gönderi topla.

**Araçlar (orijinal pakete göre):**
- **Apify:** LinkedIn ve X kazıyıcıları
- **Phantom Buster:** çok platformlu otomasyon
- **Dışa aktarma araçları:** platformların kendi dışa aktarma özellikleri
- **Elle toplama:** küçük veri setleri için bir tabloya kopyala-yapıştır

**Kazımadan önce:** Platformların kullanım koşulları otomatik veri toplamayı kısıtlayabilir; aracı kullanmadan önce ilgili platformun güncel koşullarını kendin oku, bu paket doğrulamadı. Gönderilerde kişisel veri (ad, fotoğraf, yorum yazanların bilgisi) bulunur: yalnız analiz için gereken alanları al, yorum yazanların bilgisini toplama, analiz bitince ham veriyi sil (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; hukuki tavsiye değildir).

**Toplanacak veri:**
- Gönderi metni
- Etkileşim metrikleri (beğeni, yorum, paylaşım, kaydetme)
- Biçim (yalnız metin, carousel, video, görsel)
- Paylaşım günü ve saati
- Kanca (ilk satır)
- Kullanılan CTA
- Konu veya tema

### 3. Analiz: Gerçekten neyin işe yaradığını çıkar

**Sayısal analiz:**
- Gönderileri etkileşim oranına göre sırala; ham sayıya değil, her hesabın kendi medyanına göre bak ([dinleme.md](dinleme.md) → uç değer gönderileri puanlamak)
- En iyi %10'u ayır
- Biçim kalıplarına bak (carousel'ler daha mı iyi?)
- Zamanlama kalıplarını kontrol et (en iyi gün ve saat)
- Konuların performansını karşılaştır

**Nitel analiz:**
- En iyi gönderiler hangi kancaları kullanıyor?
- Yüksek performanslı gönderiler ne uzunlukta?
- Hangi duygusal tetikleyiciler görünüyor?
- Hangi biçimler tekrar ediyor?
- Hangi konular sürekli iyi gidiyor?

**Cevaplanacak sorular:**
- En iyi gönderilerin ortalama uzunluğu ne?
- En iyi %10'da hangi kanca türleri en sık?
- Hangi CTA'lar en çok yorum getiriyor?
- Hangi konular en çok kaydediliyor veya paylaşılıyor?

### 4. Oyun kitabı: Kalıpları yazıya dök

Tekrar kullanabileceğin kalıpları belgele.

**Kanca kalıpları:**
```
Kalıp: "[Beklenmedik bir şey] yaptım, [şaşırtıcı sonuç] oldu"
Örnek: "Her gün paylaşmayı bıraktım, kaydedilme oranım arttı"
Neden işe yarar: Merak boşluğu + aykırılık

Kalıp: "[Belirli sayı] [şey], [sonuç]:"
Örnek: "İlk yılımızda bize iade olarak geri dönen 5 ürün sayfası hatası:"
Neden işe yarar: Belirlilik + kayıptan kaçınma

Kalıp: "[Tartışmalı görüş]"
Örnek: "Soğuk mesajla müşteri bulma devri bitti."
Neden işe yarar: Akışı kırar + tartışmaya davet eder
```

Örneklerdeki sonuçlar yer tutucudur; kendi gönderinde yalnız gerçekten yaşadığın ve kanıtlayabildiğin sonucu yaz.

**Biçim kalıpları:**
- Carousel: kanca karesi → problem → çözüm adımları → CTA (çerçeveler: [carousel-cerceveleri.md](carousel-cerceveleri.md))
- Dizi: kanca → vaat → teslim → özet → CTA
- Hikâye gönderisi: kanca → kurulum → çatışma → çözüm → ders

**CTA kalıpları:**
- Gerçek soru: "Sen olsan buna ne eklerdin?" (cevabını gerçekten merak ettiğinde)
- Görüş: "Sen bu işi hangi yöntemle yapıyorsun?"
- Paylaşım: "Bunu ekibinle konuşmak istersen gönder"

Orijinaldeki "Katılıyor musun?", "Buna ihtiyacı olanı etiketle" ve "Sonra okumak için kaydet" kapanışları SKILL.md'deki yapay zekâ kokusu kurallarına göre etkileşim yemidir; kalıp olarak sayıp listede tut ama kendi gönderinde kullanma. "Etiketle" kapanışı bir ödüle bağlanırsa çekiliş kurallarına girer: `pazarlama:pazarlama-mevzuati` → `references/cekilis-ve-kampanya.md` (hukuki tavsiye değildir).

### 5. Ses: Kalıplara kendi sesini ekle

Kanıtlanmış kalıpları şu ilkelerle kendine mal et. Hitap marka sesindeki gibi kalır (`.agents/urun-pazarlama.md` → **Marka sesi** → **Hitap**).

**"Bir şeyi çözmüş akıllı arkadaş"**
- Bir arkadaşına mesajla tavsiye veriyormuş gibi yaz
- Ders verme, keşfini paylaş
- "Şunu yapmalısın" yerine "Şunu fark ettim"
- Yardım et, vaaz verme

**Belirli olan belirsizden iyidir**
```
❌ "İyi bir ciro yaptım"
✅ "İlk ayda 312 sipariş aldım"

❌ "Biraz zaman aldı"
✅ "47 gün sürdü"

❌ "Birçok kişi"
✅ "2.847 kişi"
```
Sayılar yalnız gerçek ve kanıtlanabilirse yazılır; uydurma belirlilik, belirsizlikten kötüdür.

**Kısa yaz, nefes aldır, yerine oturt**
- Cümle başına bir fikir
- Satır sonlarını cömert kullan
- Önemli noktayı tek başına bırak
- Ritim kur: kısa, kısa, daha uzun açıklama

```
❌ "İşimi üç yıl boyunca yanlış kurdum ve sonunda başarının sırrının daha az şeye odaklanıp onları çok iyi yapmak olduğunu fark ettim."

✅ "Üç yıl yanlış kurdum.

Sonra fark ettim: Daha az ürün, daha iyi yapılmış. Kataloğu yarıya indirdik, iade oranı düştü."
```

Ritim bütün gönderiyi alt alta tek cümleye çevirmek demek değildir; SKILL.md'deki "alt alta tek cümle" kokusuna dikkat et. Paragraf yaz, satırı bir insanın duraklayacağı yerde kır.

**Duygudan yaz (gerçekse)**
- Ne hissettiğinle başla, ne yaptığını sonra anlat
- Duygu kelimeleri kullan: sinirli, heyecanlı, korkmuş, kafayı takmış
- Gerçekse kırılganlığını göster
- Duyguyu derse bağla

```
❌ "Fiyatlandırma hakkında öğrendiklerim"

✅ "Fiyatları artırmaktan korkuyordum.

E-postayı gönderirken bir saat bekledim. İptal eden üç müşteri oldu; kalanların hiçbiri fiyatı sormadı."
```

Arkasında gerçek bir olay olmayan "çok korkmuştum" açılışı sahte kırılganlıktır ve okur bunu sezer.

### 6. Dönüşüm: İlgiyi eyleme çevir

Etkileşimden iş sonucuna köprü kur.

**Yumuşak dönüşümler:**
- Biyografide veya yorumlarda bülten kaydı
- Takip yorumlarında ücretsiz kaynak teklifi
- DM tetikleyicileri ("Yoruma X yaz, sana göndereyim"): kişi DM'de içeriği istediği için gönderirsin; aynı kanaldan sonradan kampanya mesajı atmak ayrı izin ister (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` ve `references/kvkk.md`; hukuki tavsiye değildir)
- Profil ziyareti → net CTA'lı, düzenli profil
- WhatsApp'a yönlendirme: profilde veya gönderide hazır mesajlı WhatsApp bağlantısı (kanal başına ayrı mesaj, ölçüm için SKILL.md → Ölçüm)

**Doğrudan dönüşümler:**
- Bağlantı yorumda (LinkedIn'de gönderi gövdesinde değil; orijinal pakete göre)
- Değerli içeriğin içinde bağlamına oturan ürün anışı
- İşini doğal olarak gösteren müşteri vakası gönderisi (müşterinin izniyle)
- "Bu konuda yardım istersen DM at" (seyrek)

---

## Formül

```
1. Zaten işe yarayanı bul (tahmin etme)
2. Kalıpları çıkar (kanca, biçim, CTA)
3. Üstüne kendi gerçek sesini koy
4. Kendi verinle test et ve geliştir
```

Başkasının görüntüsünü, metnini veya videosunu kullanma; kalıbı al, içeriği kendin üret. Rakip hesapların içeriğini kendi reklamında göstermek karşılaştırmalı reklam kurallarına girer: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir).

## Tersine çözme kontrol listesi

- [ ] Nişteki en iyi 10-20 üretici belirlendi (Türkçe ve gerekiyorsa global)
- [ ] Analiz için 500+ gönderi toplandı (platform koşulları ve kişisel veri kontrol edildi)
- [ ] Hesabın kendi medyanına göre etkileşim oranıyla sıralandı
- [ ] En iyi 10 kanca kalıbı belgelendi
- [ ] En iyi 5 biçim kalıbı belgelendi
- [ ] En iyi 5 CTA kalıbı belgelendi (etkileşim yemi ayıklandı)
- [ ] Ses kuralları yazıldı (belirlilik, kısalık, gerçek duygu, hitap)
- [ ] Kalıplardan şablon kitaplığı kuruldu ([gonderi-sablonlari.md](gonderi-sablonlari.md))
- [ ] Kendi içerik performansın için takip kuruldu; kalıcı dersler `.agents/urun-pazarlama.md` → **Öğrenilenler**
