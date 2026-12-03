# Plan Şablonu: 13 Bölümlük Yapı

Bu skill'in ürettiği her pazarlama planının standart şablonu. Her bölümün bir amacı, bir yapısı ve neyin taslaklanacağını söyleyen notları vardır.

Kurgusal örnek plan ([ornek-plan.md](ornek-plan.md)) donanım ve yazılımı birlikte satan bir tüketici markası için hazırlanmış tek bir örnektir. Onun kanal karışımını, bölüm uzunluklarını veya rakamlarını kopyalama; somutluk düzeyini örnek al: sorumlusu atanmış hamleler, gerekçeli atlanan fikirler ve adı konmuş açık kararlar.

**Para ve tarih yazımı:** Tutarlar TL ile ve Türkçe sayı biçimiyle yazılır (12.500 TL; ondalıkta virgül). Enflasyon mutlak rakamları hızla eskittiği için bütçe mümkün olduğunca gelire oranla da verilir; her mutlak TL tutarının yanına tarih notu ("Aralık 2026 itibarıyla") ve KDV dâhil/hariç bilgisi eklenir. Tarihler GG.AA.AAAA biçimindedir.

---

## Başlık bloğu

```markdown
# {Müşteri} — Pazarlama Planı v1

**Hazırlayan:** {Hazırlayanın rolü}
**Kimin için:** {Kurucular / yönetim ekibi}
**Tarih:** GG.AA.AAAA
**Durum:** Taslak v1, ekip değerlendirmesi için
```

---

## 1. bölüm: Yönetici özeti

**Amaç:** Alıp paylaşılabilir olmak. Kurucu bunu düzenlemeden bir yönetim kurulu güncellemesine veya yatırımcı e-postasına yapıştırabilmeli.

**Uzunluk:** 400-700 kelime. Sıkı.

**Yapı:**
1. **Tek cümlelik çerçeve.** Bu plan neyi en iyilemeye çalışıyor? "Daha çok gelir" olmaz; bu müşteriye, bu aşamada özgü bir şey olmalı.
2. **Kaldıraca göre sıralanmış üç büyük bahis.** Her biri bir paragraf. Bahis = ekibin sermayesini ve dikkatini nereye vermesi gerektiğine dair yüksek güvenli bir tez.
3. **On iki ay sonra, makul bir senaryoyla tablo.** Madde listesi. Plan döneminin sonundaki makul durum. Yatırımcının okuyabileceği dilde.
4. **90 günlük öncelikler.** Numaralı liste. İlk çeyrekte çıkacak altı kadar hamle.

**Ses notları:**
- Müşterinin sesine ve hitabına (sen/siz) uy
- Doğrudan, kurucunun okuyacağı dil; pazarlama jargonu yok
- Soyutlama yerine adlar ve sayılar (belirli kanallar, belirli ölçütler)
- Önemli olduğu yerde ödünleşimleri açıkça adlandır

---

## 2. bölüm: Stratejik çerçeve

**Amaç:** Konumlandırmayı, ICP'yi, iş modeli mantığını ve marka sesini, her ekip üyesinin veya yeni çalışanın yön bulmak için okuyabileceği tek sayfaya indirmek.

**Uzunluk:** 800-1500 kelime.

**Yapı:**

### {Şirket} tek cümleyle nedir
Konumlandırma belgesinden, yatırımcı sunumundan veya kurucunun dilinden alınır (`.agents/urun-pazarlama.md` varsa oradan).

### Sahiplendiğimiz kategori
Şirket yeni bir kategori mi yaratıyor, var olanı yeniden mi tanımlıyor, yoksa tanımlı bir kategoride mi rekabet ediyor? Adını koy. Kategoriyi tanımlayan çerçeveyi 2-3 cümleyle yaz. Kaynağını belirt (kurucunun sözleri, ICP belgesi vb.).

### Kimin için varız (ICP, özetle)
Demografi veya firmografi + söylenen sorun ile gerçek sorun + gerçekte ne satın aldıkları. Sıkı, 4-6 madde.

### İş modelinin mantığı
Şirket nasıl para kazanıyor? Müşteri edinmenin birim ekonomisi teorisi ne? Katlanan kanal tezi (varsa) ne? Yatırımcı sunumundan, finansal modelden veya kurucunun anlatımından alınır. Satış kanalları (kendi site, pazaryeri, uygulama mağazası, WhatsApp, bayi) ve ödeme alışkanlıkları (taksit, kapıda ödeme, abonelik) burada adlandırılır; marjı ve kanal seçimini doğrudan etkilerler.

### Pazar kalitesi kapısı
Ürünün çözdüğü sorunun büyüklük × sıklık matrisinde hangi çeyrekte olduğu (bkz. `SKILL.md` → "Pazar kalitesi kapısı"). Zayıf bir çeyrekteyse açıkça söyle ve 13. bölümün açık kararlarına taşı.

### Marka sesi (pazarlık dışı)
Müşterinin belgelenmiş ses kuralları varsa listele. Hitap (sen/siz). EVET / HAYIR kelime listesi. CTA kuralları. Ton. Temel anlatım biçimi (davet eden, açıklayan, hikâye anlatan vb.). Planın diğer her bölümü bunlara uyar.

**Ses notları:**
- Bu bölüm en çok "eldeki materyalden alınan" bölümdür; konumlandırma uydurma. Var olanı yüzeye çıkar.
- Konumlandırma belirsizse veya materyaller arasında çelişiyorsa 13. bölümün açık kararlarına yaz ve `pazarlama:urun-pazarlama` ile netleştirmeyi öner.

---

## 3. bölüm: Mevcut durum

**Amaç:** Planı gerçeğe bağlamak. Ekip, bütçe, süren işler ve takılan işler *bugün* ne durumda?

**Uzunluk:** 1000-2000 kelime.

**Yapı:**

### Ekip yapısı (pazarlama yüzeyi)
Pazarlamaya dokunan herkesin tablosu:

| Kişi (rol) | Rol | Pazarlama yüzeyi |
|---|---|---|

Boşluklar konusunda dürüst ol. Henüz pazarlama işe alımı yoksa ne zaman gerekeceğini ve hangi rol olacağını söyle ([ekip-ve-ajans-modeli.md](ekip-ve-ajans-modeli.md): ilk işe alım π-biçimli bir strateji uzmanı olmalı, unvanı da Pazarlama Direktörü veya CMO değil, Yönetici ya da Lider olmalı).

### Pazarlama bütçesi (bugün)
- Ücretli edinme: aylık X TL (KDV dâhil/hariç, tarih notu)
- Araç yığını: tahmini maliyetleriyle liste
- Ajans, danışman, yarı zamanlı yönetici ücretleri: liste
- Personel: liste
- Pazaryeri reklam ve kampanya katılım giderleri (varsa)
- Harmanlanmış CAC: X TL (maaşlar, içerik maliyeti, araçlar ve ajans ücretleri dâhil, yalnız reklam harcaması değil; hesap için `references/butce-planlama.md`)
- Bugünkü harcamanın yıllık gelire oranı: %X (%5-40 aralığıyla karşılaştır)

Bunun hangi finansman aşaması kademesine denk geldiğini yaz ([finansman-asamalari.md](finansman-asamalari.md)). Sonuç: 90 günlük plan, gelecekteki bütçeyi gerektiren kaldıraçlara dokunmadan neyi üretmeli?

### Büyüme aşaması
Bugünkü aşamayı adlandır (bkz. `SKILL.md` → "Büyüme örüntüleri"). Her aşamanın kendi bağlayıcı kısıtı ve baskın büyüme örüntüsü vardır ([buyume-oruntuleri.md](buyume-oruntuleri.md)). 10. bölüm bir sonraki aşamaya geçişi sıralar.

### Yasal hazırlık (planın ön koşulu)
`.agents/urun-pazarlama.md` → "Yasal hazırlık" bölümündeki durum kaydını aktar (`pazarlama:urun-pazarlama`):

| Madde | Durum (var / yok / bilinmiyor) | Plana etkisi |
|---|---|---|
| İYS kaydı ve ticari ileti onayı | | SMS, e-posta, arama ile kampanya |
| KVKK aydınlatma metni | | Formlar, bülten, lead mıknatısı |
| Çerez onayı | | Analitik, yeniden hedefleme, dönüşüm takibi |
| Mesafeli satış ve ön bilgilendirme | | E-ticaret ve abonelik satışı |
| Abonelik iptal yolu | | Abonelik ve uygulama içi satın alma |

Bu hukuki değerlendirme değil, durum kaydıdır. "Yok" veya "bilinmiyor" olan her madde 9. bölümde 1-2. haftaya iş olarak girer. Kurallar: `pazarlama:pazarlama-mevzuati` (bkz. `references/iys-ticari-ileti.md`, `references/kvkk.md`, `references/tuketici-ve-abonelik.md`; düzenlenmiş sektörde `references/sektorel-kisitlar.md`). Hukuki tavsiye değildir.

### Daha önce yapılanlar (an, sonra üstüne kur)
Tablo:

| Varlık | Durum | Pazarlamaya kaldıracı |
|---|---|---|

Geçmiş lansmanlar, basında yer alma, içerik sütunları, sertifikalar, tanınmış kullanıcılar burada anılır. **Önemli:** Ekibin gurur duyduğu işi yok sayan bir plan yazma.

### Süren işler (taslağı hazır, yayımlanmamış)
Tablo:

| İş | Durum | Engel |
|---|---|---|

Engeller konusunda dürüst ol. Engel "zaman yok" veya "karar verilmedi" ise 13. bölümün açık kararlarına gider.

### Takılan işler (bu çeyrek çözülmeli)
Tablo:

| Sorun | Hiçbir şey yapmamanın bedeli | Eylem |
|---|---|---|

Takılan işler, 90 günlük planın ilk haftalarında odaklanılacak en kaldıraçlı yerlerdir.

### Puanlama özeti
`references/mevcut-durum-puanlamasi.md` ile 17 başlıklı puanlı özet.

Önceden puanlanmış bir denetim varsa o puanları yapıştır. Yoksa eldeki materyalden puanla ve başlığın altına "materyalden puanlandı" yaz.

| # | Başlık | Puan | Not |
|---|---|---|---|
| 1 | Konumlandırma | 0-5 | |
| 2 | Müşteri araştırması | 0-5 | |
| ... | ... | ... | ... |
| 17 | Uluslararasılaşma | 0-5 | |

**Toplam: X / 85 (%Y).** Güçlü ve zayıf yanların *biçimini* not et; planın geri kalanının kapattığı boşluk o biçimdir.

**Ses notları:**
- Dürüstlük, cilalı görünüşten önce gelir. Müşterinin ölçümleri kötüyse adını koy. Kurucular şekerle kaplanmış ifadenin ardındakini okur.

---

## 4. bölüm: Edinme

**Amaç:** "Bizi tanımayanlar bizden nasıl haberdar oluyor?" sorusunu cevaplamak. Her kanalı haritalamak: bugünkü durum, planlanan hamleler, atlananlar (gerekçesiyle).

**Uzunluk:** 1000-1800 kelime.

**Yapı:**

### Mevcut durum
Kısa. Bugün ne çalışıyor, ne çalışmıyor, veri kanal karışımı hakkında ne söylüyor.

### Plan
Numaralı "hamleler". Her hamle kanalı, tezi ve somut işi anlatan bir paragraftır (3-6 cümle). Türkiye'de sık görülen hamleler (müşteri tipine göre seç, hepsini koyma):

- **Hamle 1: SEO ve içerik.** Varsa SEO planına atıf. Yoksa anahtar kelime araştırması (Türkçe ekler ve karaktersiz aramalar dâhil), sütun ve alt içerik yapısı, yayın sıklığı. → `pazarlama:seo-denetimi`, `pazarlama:icerik-stratejisi`, `pazarlama:yapay-zeka-seo`, `pazarlama:programatik-seo`
- **Hamle 2: Pazaryeri mağazası** (e-ticaret). Hangi pazaryerleri, ürün kartı kalitesi, kampanya katılımı, marj hesabı (komisyon, kargo, hizmet bedeli, iade payı; oranlar satıcı panelinden). → `pazarlama:pazaryeri-listeleme`
- **Hamle 3: Uygulama mağazası iyileştirme** (mobil uygulama). Sayfa yeniden yazımı, ekran görüntüsü testleri, Türkçe anahtar kelime hedefleme. → `pazarlama:uygulama-magazasi`
- **Hamle 4: Kurucunun kanalları ve sosyal medya.** B2B ve SaaS için LinkedIn, teknoloji için X, tüketici için Instagram, TikTok ve YouTube. Sıklık, konular, sorumlular. → `pazarlama:sosyal-medya`, `pazarlama:video`
- **Hamle 5: WhatsApp ve Instagram DM'den satış.** Mesajdan siparişe akış, hazır cevaplar, ticari ileti onayı. → `pazarlama:sms-ve-whatsapp`
- **Hamle 6: Yerel görünürlük** (fiziksel konumu veya hizmet bölgesi olanlar). Google İşletme Profili, yorumlar, il/ilçe sayfaları. → `pazarlama:seo-denetimi`, `pazarlama:programatik-seo`
- **Hamle 7: Basın ve güvenilirlik.** Güvenilirlik dayanağı ne? Nasıl yayılır? → `pazarlama:halkla-iliskiler`, `pazarlama:dizin-kayitlari`
- **Hamle 8: Etkinlik ve fuarlar** (uygunsa). Yüz yüze etkinlik, fuar, konferans, webinar; edinme mi aktivasyon mu rolü. → `pazarlama:etkinlikler`
- **Hamle 9: Etkileyici ve içerik üreticileri.** Reklam etiketi ve sözleşme dâhil. → `pazarlama:etkileyici-pazarlama`
- **Hamle 10: Ortaklık ve topluluk.** → `pazarlama:ortak-pazarlama`, `pazarlama:topluluk-pazarlama`
- **Hamle 11: B2B satış desteği ve giden erişim.** Başarı hikâyeleri, ortak sayfaları, sektöre özel içerik, soğuk erişim (tacir/esnaf istisnası ve İYS kuralıyla). → `pazarlama:satis-destegi`, `pazarlama:musteri-adayi-bulma`, `pazarlama:soguk-eposta`
- **Hamle 12: Ücretli katman (bütçe açıldığında).** Google Arama ve Alışveriş, Meta (Instagram ve Facebook, WhatsApp'a tıklama reklamları dâhil), TikTok, LinkedIn, pazaryeri içi reklamlar, Apple Ads (orijinal pakete göre Apple Search Ads'in yeni adı; Türkiye'de hangi yerleşimlerle sunulduğunu güncel resmî sayfadan kontrol et). Belirtilen finansman aşamasına kadar bekletilir. → `pazarlama:reklam-yonetimi`, `pazarlama:reklam-kreatifi`

### 90 günlük edinme hamleleri
İlk çeyrekte çıkacak işlerin hafta hafta dökümü.

### 12 aylık edinme görünümü
Çeyrek çeyrek varılacak durum (Ç1 / Ç2 / Ç3 / Ç4).

### Skill'ler ve araçlar
- **Skill'ler:** ilgili `pazarlama:<ad>` skill'leri (yukarıdaki hamlelerin yanında yazılı olanlar)
- **Araçlar ve bağlantılar:** Google Ads, Search Console, GA4, Meta Business, pazaryeri satıcı paneli, Ahrefs veya benzeri SEO aracı, sosyal medya planlama aracı; her biri "bağlı" veya "ileride" diye işaretli

---

## 5. bölüm: Aktivasyon

**Amaç:** "Bizi deneyen, onu dönüştüren bir deneyim yaşıyor mu?" sorusunu cevaplamak.

**Uzunluk:** 800-1500 kelime.

**Yapı:** Edinme ile aynı (Mevcut durum / Plan / 90 gün / 12 ay / Skill'ler ve araçlar).

**Sık görülen hamleler:**
- Temel onarımlar (bozuk kayıt, bozuk ilk kullanım kapıları, ödeme adımında çalışmayan seçenekler vb.)
- İlk kullanım testleri veya yeniden kurulumu (bu aşamada çoğu zaman en kaldıraçlı hamle)
- Uygulama mağazası sayfasını yeniden yazmak (Edinme'yle kesişir)
- Yaşam döngüsü akışlarının yayın sırası (ilk kullanım e-postaları hemen mi, ürün oturunca mı)
- Ödeme duvarı ve fiyat gözden geçirmesi (çoğu zaman Aktivasyon × Gelir)
- E-ticarette ilk sipariş: ödeme sayfası (taksit tablosu, kapıda ödeme, havale/EFT), kargo eşiği, güven işaretleri, sepeti terk edenlere hatırlatma

### Skill'ler ve araçlar
`pazarlama:ilk-kullanim`, `pazarlama:kayit-akisi`, `pazarlama:odeme-duvari`, `pazarlama:donusum-optimizasyonu`, `pazarlama:acilir-pencereler`, `pazarlama:metin-yazarligi`, `pazarlama:ab-testi`, `pazarlama:lead-miknatisi`, `pazarlama:ucretsiz-araclar`.

---

## 6. bölüm: Elde tutma

**Amaç:** "Dönüşen kalıyor mu, kullanımı derinleşiyor mu?" sorusunu cevaplamak.

**Uzunluk:** 800-1500 kelime.

**Yapı:** Yukarıdakiyle aynı.

**Sık görülen hamleler:**
- Yaşam döngüsü akışları (satın alma sonrası, uzaklaşan kullanıcı, geri kazanma); e-posta, SMS ve WhatsApp, onay ve İYS kaydıyla
- Abonelik ve ileti tercih merkezleri
- İptal ölçümlerinin uzlaştırılması (ölçüm tanımları farklı panellerde çoğu zaman tutmaz)
- Donanımdan yazılıma aktivasyon yolları (karma işletmelerde)
- Yıllık planı öne çıkarma testleri (önceden seçili getirmeden: ödeme ekranında planı önceden seçili sunmak Reklam Kurulu kararlarında yönlendirici arayüz sayıldı; `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 12) (Gelir'le kesişir)
- Başarısız ödeme kurtarma (kart süresi dolması, limit yetersizliği)
- Yorum ve şikâyet yönetimi (Google Yorumları, Şikayetvar, pazaryeri ve uygulama mağazası yorumları)

### Skill'ler ve araçlar
`pazarlama:eposta-akislari`, `pazarlama:sms-ve-whatsapp`, `pazarlama:abone-kaybi`, `pazarlama:metin-yazarligi`, `pazarlama:odeme-duvari`, `pazarlama:topluluk-pazarlama`.

---

## 7. bölüm: Tavsiye

**Amaç:** "Kalan kullanıcılar yeni kullanıcı getiriyor mu, hangi maliyetle?" sorusunu cevaplamak.

**Uzunluk:** 500-1200 kelime.

**Yapı:** Yukarıdakiyle aynı.

**Sık görülen hamleler:**
- Elçi veya satış ortaklığı programını başlatmak (kendiliğinden gelen ilgi varsa onunla başla)
- Ürüne yerleştirilmiş, değeri gördükten sonra paylaşma anları
- Kurucunun görünürlüğü (ilk tavsiye eden olarak kurucu)
- Uzun vadeli uzman, rehber veya sertifikalı uygulayıcı ağı
- Hediye akışları (tüketici ürünü, donanım)

Ödül ve komisyon ödemelerinin vergisi ve belgesi muhasebeciyle teyit edilir; çekiliş benzeri kurgular ve etkileyici açıklaması için `pazarlama:pazarlama-mevzuati` (bkz. `references/cekilis-ve-kampanya.md`, `references/reklam-ve-etkileyici.md`, `references/teyit-gerekenler.md`). Hukuki tavsiye değildir.

### Skill'ler ve araçlar
`pazarlama:tavsiye-programi`, `pazarlama:sosyal-medya`, `pazarlama:eposta-akislari` (elçi yaşam döngüsü için), `pazarlama:etkileyici-pazarlama`, `pazarlama:metin-yazarligi`.

---

## 8. bölüm: Gelir

**Amaç:** "Ne fiyat istiyoruz, kim ödüyor, gelir nasıl katlanıyor?" sorusunu cevaplamak.

**Uzunluk:** 500-1200 kelime.

**Yapı:** Yukarıdakiyle aynı.

**Sık görülen hamleler:**
- Fiyat denetimi (bugün gerçekte tahsil edilen ile listelenen; taksit vade farkı, havale/EFT indirimi, pazaryeri komisyonu dâhil)
- Yıllık planı öne çıkarma testleri (önceden seçili getirmeden)
- Donanım ile yazılımı paketlemenin resmîleştirilmesi (karma işletmelerde)
- Mağaza ve satış sayfası iyileştirme
- Teklif tasarımı (paket, hediye, garanti, kampanya dönemleri)
- B2B başarı hikâyeleri ve satış materyali
- Uzun vadeli değer havuzları (veri lisanslama, kurumsal genişleme); 12 aylık planda uygulanmaz, işaretlenir

Fiyat ve indirim duyuruları için: `pazarlama:pazarlama-mevzuati` (bkz. `references/indirim-ve-fiyat.md`). Hukuki tavsiye değildir.

### Birim ekonomisi
Zorunlu tablo:

| Ölçüt | Değer | Not |
|---|---|---|
| ARPC (müşteri başına ortalama aylık gelir) | X TL | Ödeme altyapısından veya faturalandırma sisteminden; KDV hariç |
| Harmanlanmış CAC | X TL | Yalnız reklam değil, bütün pazarlama maliyetleri |
| Yıllık elde tutma oranı | %X | 1 − yıllık iptal oranı |
| LTV (kaba) | X TL | ARPC × 12 / yıllık iptal oranı |
| LTV / CAC | X | Sağlık ölçütü: > 3 |

E-ticarette ARPC yerine ortalama sepet tutarı (AOV) × yıllık sipariş sıklığı × brüt marj kullanılır; marjda komisyon, kargo, iade payı ve ödeme komisyonu düşülür.

Bunlar 10. bölümdeki bütçe hesabını besler. Herhangi biri bilinmiyorsa 13. bölümde en önemli açık karar olarak işaretle.

### Skill'ler ve araçlar
`pazarlama:fiyatlandirma`, `pazarlama:teklif-tasarimi`, `pazarlama:odeme-duvari`, `pazarlama:satis-destegi`, `pazarlama:gelir-operasyonlari`, `pazarlama:ab-testi`, `pazarlama:pazaryeri-listeleme`.

---

## 9. bölüm: 90 günlük yol haritası

**Amaç:** Taktik uygulama katmanı. Her hamle belli bir haftada, bir sorumluyla çıkar.

**Uzunluk:** Düzyazı değil, tablo. Mümkünse tek basılı sayfaya sığmalı.

**Yapı:** 2-3 haftalık dört koşu (sprint):

### 1-2. haftalar: Engelleri kaldır
En yüksek güvenli, en düşük maliyetli değişiklikler. Bozuk olanları kaldırmak. Yasal hazırlıktaki "yok" ve "bilinmiyor" maddeleri buraya girer (İYS kaydı, aydınlatma metni, çerez onayı, mesafeli satış metinleri, abonelik iptal yolu); bunlar tamamlanmadan onlara bağlı kampanya hamleleri başlamaz.

| Hamle | Aşama | Sorumlu |
|---|---|---|

### 3-4. haftalar: Temel
Sütun niteliğinde, temel işler. Alan adlarının birleştirilmesi. İlk içerik. İlk akışların yayına çıkması. İlk testler.

### 5-8. haftalar: Hız
Katlanan iş başlar. İçerik sıklığı. Tekrarlanan testler. Kanal ölçekleme.

### 9-12. haftalar: Katlan
İkinci kuşak hamleler. Katmanlı taktikler. 90 gün değerlendirmesine hazırlık.

**Takvim kontrolü:** 90 günlük dönem Türkiye takvimindeki bir yoğun döneme denk geliyorsa (bkz. 10. bölümdeki Türkiye takvimi), o döneme hazırlık işleri haftalara yerleştirilir: kampanya ve teklif hazırlığı, içeriklerin dönemden önce yayında olması, pazaryeri kampanya başvuruları, kargo ve stok kapasitesi.

---

## 10. bölüm: 12 aylık görünüm

**Amaç:** Finansman aşaması kilitleri açıkça adlandırılmış, savunulabilir bir büyüme örüntüsüne bağlanmış çeyreklik kilometre taşları.

**Uzunluk:** Her çeyrek için bir alt bölüm, her biri yaklaşık 250-400 kelime. Üstte bütçe yöntemini ve büyüme örüntüsünü adlandıran kısa bir çerçeve paragrafı ve Türkiye takvimi tablosu.

### Çerçeve (10. bölümün başı)

Açıkça yaz:
- **Kullanılan bütçe yöntemi.** 1. yöntem (gelire dayalı, yıllık gelirin %5-40'ı) veya 2. yöntem (hedefe dayalı formül). Bkz. `references/butce-planlama.md`. Hesabı göster.
- **Yıllık toplam bütçe** + deneme payı (+%10-20). TL tutar tarih notlu ve KDV dâhil/hariç bilgili; yanında gelire oranı.
- **Ulaşılacak yıl sonu gelir hedefi.** Garanti değil, dürüst bir tahmin; bkz. `references/olcum-cercevesi.md` → "Tahminlerde gerçeklik payı". Enflasyon ortamında hedefi nominal TL'nin yanında reel büyümeyle de ver (müşteri sayısı, sipariş adedi veya fiyat artışından arındırılmış gelir).
- **Beklenen büyüme örüntüsü.** Doğrusal (her ay öngörülebilir bir MRR artışı), basamaklı (bilinçli sıçramalar arasında düzlük) veya üst üste S-eğrileri. Girişim sermayeli, A serisi ve sonrası şirketlerde 3-3-2-2-2 kuralına göre konumla ve planın ona uyup uymadığını ya da bilerek farklı bir yol seçtiğini göster ([buyume-oruntuleri.md](buyume-oruntuleri.md)).

### Türkiye takvimi (10. bölümün başı)

Planın 12 ayını Türkiye'nin pazarlama takvimine yerleştir. Yalnız müşterinin kategorisine dokunan dönemleri koy; her yıl kayan tarihleri resmî takvimden kontrol et.

| Dönem | Kimin için önemli | Planda karşılığı |
|---|---|---|
| Yılbaşı ve ocak | E-ticaret (hediye), abonelik ve uygulamalar ("yeni yıl hedefleri"), B2B (yeni bütçe dönemi) | Kampanya, yıllık plan teklifi, yeni yıl içeriği |
| Sevgililer Günü (şubat) | Hediye, moda, kozmetik, çiçek, deneyim | Hediye rehberi, paket teklifleri |
| Ramazan, Ramazan Bayramı, Kurban Bayramı (her yıl yaklaşık 11 gün öne kayar) | Gıda, giyim, ev, seyahat, hediye; birçok kategoride tüketim saatleri değişir | Bayram öncesi kampanya, kargo ve teslim süresi planı, bayram tatilinde destek kapasitesi |
| Anneler Günü (mayıs), Babalar Günü (haziran) | Hediye kategorileri | Hediye rehberi, kampanya |
| Karne, yaz tatili, okul açılışı | Eğitim, kırtasiye, çocuk, seyahat, eğitim uygulamaları | Sezon kampanyası; tarihleri Millî Eğitim Bakanlığının takviminden al |
| Kasım indirim dönemi: 11.11, Efsane Cuma / Black Friday | E-ticaret ve pazaryeri satıcıları, abonelik indirimleri | Haftalar önceden hazırlık, pazaryeri kampanya başvurusu, stok ve kargo, indirim kuralları |
| Yıl sonu bütçe dönemi ve fuar takvimi | B2B, SaaS, ajans ve danışmanlar | Teklif ve satış materyali, fuar katılımı |
| Millî bayramlar ve anma günleri (23 Nisan, 19 Mayıs, 30 Ağustos, 29 Ekim, 10 Kasım) | Herkes | Kutlama dili ölçülü olur; 10 Kasım gibi anma günlerinde indirim ve satış içeriği planlanmaz |

Ayrıntılı içerik takvimi: `pazarlama:icerik-stratejisi` (Türkiye içerik takvimi bölümü). Kampanya teklifleri: `pazarlama:teklif-tasarimi`. İndirim ve kampanya kuralları: `pazarlama:pazarlama-mevzuati` (bkz. `references/indirim-ve-fiyat.md`, `references/cekilis-ve-kampanya.md`). Hukuki tavsiye değildir.

### Yapı (her çeyrek için)

#### Ç{N}: {X}-{Y}. aylar

**Finansman durumu:** {kademe} ([finansman-asamalari.md](finansman-asamalari.md))

**Odak:** Çeyreğin tek cümlelik odak teması.

**Takvimdeki dönemler:** Bu çeyreğe düşen Türkiye takvimi dönemleri ve hazırlık işleri.

**Ç{N} sonunda varılacak durum:**
- Madde listesi (5-8 madde)

**KPI hedefleri:** 3-5 somut sayısal hedef.

**Kanal / Ürün / Pazar S-eğrisi konumu:** Hangi eğriler büyüyor, hangileri düzleşiyor, bu çeyrek hangi yeni eğri hazırlanıyor ([buyume-oruntuleri.md](buyume-oruntuleri.md) → "Büyüme eğrilerini katmanlamak").

---

## 11. bölüm: Pazarlama operasyon yığını

**Amaç:** Dış pazarlama yöneticisi planının fark yaratan kısmı. Küçük bir ekibin yapay zekâ destekli araçlarla, her kanal için işe alım yapmadan planı nasıl uyguladığını göstermek.

**Uzunluk:** Tablolar + kısa açıklama.

**Yapı:**

### Tez
İlkeyi anlatan 1-2 paragraf: küçük ekip + pazarlama skill'leri + bağlı araçlar (MCP/API) = daha büyük bir ekibin çıktısı.

### AARRR aşamalarına eşlenmiş skill'ler

| Aşama | Ana skill'ler | Destek skill'leri |
|---|---|---|
| Edinme | (liste) | (liste) |
| Aktivasyon | (liste) | (liste) |
| Elde tutma | (liste) | (liste) |
| Tavsiye | (liste) | (liste) |
| Gelir | (liste) | (liste) |
| Kesişen | (liste) | (liste) |

Başlangıç eşlemesi: `SKILL.md` → "Plan bileşenlerinin skill eşlemesi".

### Aşamalara eşlenmiş araçlar ve bağlantılar

| Aşama | Var olan bağlantılar | Planla eklenecek araç katmanı |
|---|---|---|

### Somut bir örnek
Yığının çalıştığını kanıtlayan tek bir operasyonel anı seç (ör. "e-posta aracına bağlı ajan sayesinde teknik olmayan kurucu, açılış toplantısında bir hoş geldin akışını canlı taslakladı"). Soyut iddiayı belirli bir olaya bağla.

### Finansman aşamasına göre açılan yetenekler

| Aşama | Ekip | Araçlar | Yayındaki kanallar |
|---|---|---|---|
| (bugün) | (liste) | (liste) | (liste) |
| (sonraki tur veya bütçe kademesi) | (fark) | (fark) | (fark) |
| ... | ... | ... | ... |

### Ekip ve ajans modeli (RACI)

Ekip ve ajans modelindeki ilkeyi uygula ([ekip-ve-ajans-modeli.md](ekip-ve-ajans-modeli.md)): strateji şirket içinde, uygulama çoğu zaman dışarıda.

| İşlev | Sahibi (şirket içi stratejik rol) | Uygulayan (çalışan / serbest çalışan / ajans) |
|---|---|---|
| Büyüme pazarlaması (talep motoru) | | |
| Ürün pazarlaması (hikâye motoru) | | |
| İçerik pazarlaması (güven motoru) | | |

Ekipte bu işlevlerden biri için stratejik sahip yoksa ilk 90 günlük hamle (9. bölüm) işe alım olmalıdır: unvanı Yönetici veya Lider, mümkünse π-biçimli; Pazarlama Direktörü veya CMO değil.

Eksik olan uygulama kapasitesiyse ilgili hücreye ekibin var olan çalışanı yerine serbest çalışanı veya küçük uzman ajansı yaz. Dışarıyla paylaşılacak müşteri verisi için veri işleme sözleşmesi ve KVKK: `pazarlama:pazarlama-mevzuati` (bkz. `references/kvkk.md`). Hukuki tavsiye değildir.

---

## 12. bölüm: Taktik fikir bankası

**Amaç:** `pazarlama:pazarlama-fikirleri` skill'indeki 139 fikrin hepsini AARRR aşamalarına ve müşteriye özgü duruma göre çapraz eşlemek.

**Uzunluk:** Uzun; tablolar kolayca 150 satırı geçebilir.

**Yapı:**

### Giriş paragrafı
Çapraz eşlemeyi açıkla: 4-8. bölümler *yapılanı* belirler. Bu bölüm *mümkün olanı* haritalar.

### Durum açıklaması

- **Şimdi (Ç1):** zaten 90 günlük planda
- **Ç2:** temel kurulduktan sonra eklenecek
- **Ç3+:** yatırım turu kapandıktan veya genel kullanıma açıldıktan sonra genişleme
- **Ç4+:** uzun vade
- **Atla / markaya uymuyor:** marka sesi veya iş modeliyle uyumsuz
- **Atla / Türkiye'de uygun değil:** `pazarlama:pazarlama-fikirleri`'nde "uygun değil/düzenlenmiş" etiketli; izinli alternatifi varsa yanına yazılır

### 12.1 Edinme fikirleri

Duruma göre (Şimdi / Ç2 / Ç3+ / Ç4+ / Atla), numarasıyla ilgili fikirlerin tabloları.

| # | Fikir | Müşteriye özgü not | Türkiye durumu |
|---|---|---|---|

### 12.2 Aktivasyon fikirleri
### 12.3 Elde tutma fikirleri
### 12.4 Tavsiye fikirleri
### 12.5 Gelir fikirleri
### 12.6 Kesişen / marka temeli fikirleri

### Fikir bankası özeti
- AARRR aşamasına göre sayılar
- Atlananların sayısı, gerekçesiyle
- Planın, kullanılabilir taktik yüzeyin yüzde kaçını kapsadığı
- Bunun müşterinin aşaması hakkında ne kanıtladığı

Kaynak eşleme: `pazarlama:pazarlama-fikirleri` → `references/fikirler-kategoriye-gore.md` (139 fikir, numaraları ve Türkiye durumu) ve fikir çapraz tablosu ([fikir-capraz-tablosu.md](fikir-capraz-tablosu.md): AARRR eşlemesi). Taslak sırasında müşteriye özgü filtreleri uygula (marka sesi bazılarını eler; finansman aşaması bazılarının zamanını kaydırır).

---

## 13. bölüm: Ölçüm, RACI, açık kararlar, ekler

**Amaç:** Operasyonel kapanış. Planın nasıl ölçüleceğini, kimin neyin sahibi olduğunu, neyin hâlâ belirsiz olduğunu ve derin belgelerin nerede bulunacağını tanımlamak.

**Yapı:**

### Ölçüm: önemli olan ölçütler

**Kuzey yıldızı (önerilen):** İş modeli tezini yakalayan tek ölçüt. Donanım + yazılım satan bir tüketici markasında harmanlanmış LTV / harmanlanmış CAC olabilir; bir B2B SaaS'ta net gelir elde tutma (NRR) × NPS; bir pazaryeri girişiminde komisyon oranı × aylık işlem yapan kullanıcı; bir e-ticaret satıcısında tekrar satın alma oranı × AOV × sıklık. Şirkete özgü olsun. Ayrıntı: `references/olcum-cercevesi.md`.

**AARRR aşamasına göre öncü göstergeler:** Tablo:

| Aşama | Öncü göstergeler |
|---|---|
| Edinme | ... |
| Aktivasyon | ... |
| Elde tutma | ... |
| Tavsiye | ... |
| Gelir | ... |

**Değerlendirme ritmi:**
- Haftalık: kim kiminle, ne üzerine görüşüyor
- Aylık: kim neyi değerlendiriyor
- Çeyreklik: planı yeniden ayarlama tetikleyicisi

### RACI

| Alan | Yapan (R) | Hesap veren (A) | Danışılan (C) | Bilgilendirilen (I) |
|---|---|---|---|---|

Sık görülen alanlar: stratejik plan, marka sesi, uygulama/ürün geliştirme, yaşam döngüsü, SEO içeriği, uygulama mağazası, pazaryeri mağazası, WhatsApp ve müşteri iletişimi, kurucunun sosyal medyası, etkinlikler, elçiler, B2B satış, fiyat, yatırımcı anlatısı, yasal hazırlık (İYS, KVKK), gelecek işe alımlar.

### Planı engelleyen açık kararlar

Etki büyüklüğüne göre sıralı. Her biri: ad + etki + neyi engellediği.

1. (en yüksek etki) ...
2. ...
8. (en düşük etki) ...

### Ekler: derin belge bağlantıları

**Bu depoda yayımlananlar / ekiple paylaşılanlar:** {ortak depodaki belgelerin göreli yolları}

**Kurucunun yazdığı stratejik bağlam** (iç bilgi bankası): {ekibin plan deposu dışında erişebildiği belgelerin adları}

**Hazırlayanın çalışma taslakları** (henüz yayımlanmamış): {adları ve hazırlayandan nasıl erişileceği}

---

## Kapanış satırı

```markdown
*{Müşteri} Pazarlama Planı v1. Hazırlayan: {Hazırlayanın rolü}, {Tarih}. Ekip değerlendirmesi ve tartışması için.*
```

---

## Bölüm bölüm "bu bölüm bitti mi?" ölçütleri

- **1. bölüm:** Şirketi tanımayan bir okur yalnız bundan şirketin büyüme tezini anlayabiliyor.
- **2. bölüm:** Marka sesi kuralları (hitap dâhil) yeni bir metin yazarının uygulayabileceği kadar açık.
- **3. bölüm:** "Süren işler"in her birinin sorumlusu ve engeli yazılı; yasal hazırlık tablosu dolu.
- **4-8. bölümler:** Her hamle bir skill (`pazarlama:<ad>`) ve bir araç adlandırıyor.
- **9. bölüm:** Her satırın sorumlusu var; yasal hazırlık eksikleri 1-2. haftalarda.
- **10. bölüm:** Her çeyrek finansman aşamasını ve Türkiye takvimindeki dönemlerini açıkça adlandırıyor.
- **11. bölüm:** En az bir somut operasyonel örnek yığın tezini kanıtlıyor.
- **12. bölüm:** Atlama listesinde gerekçe var, yalnız yokluk değil.
- **13. bölüm:** Kuzey yıldızı bu şirkete özgü (genel "ARR büyümesi" değil).
