# Spor ve Sağlıklı Yaşam: Çözümleme Rehberi

Bu rehberi hedef bir spor salonu, butik stüdyo (pilates, yoga, boks gibi), franchise spor markası ya da bir sağlıklı yaşam uygulaması, koç veya programıysa yükle. Burada büyüme, üyeliğe dönüşen bir giriş teklifidir; topluluk ve alışkanlıkla canlı tutulur ve üyelerin ne kadar kolay ayrılabildiğiyle sınırlanır.

★ işaretli sinyaller bu sektörde en çok bilgi veren kanıtlardır (orijinal paketin işaretlemesi).

Sağlık, kilo verme ve beslenme iddiaları ile takviye ürünleri düzenlenmiş alana girer: o noktada [saglik.md](saglik.md) rehberindeki uyarılar da geçerlidir. Takviye edici gıdada sağlık beyanı ve kilo kaybı iddiaları: `pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 7.

## İçindekiler
- Nasıl tanınır
- Burada büyümeyi ne sürükler
- Toplanacak sinyaller
- İçeriden bakmak
- Kopyalamayı sınırlayan kurallar
- Genellikle aktarılabilen taktikler
- Sorulacak ölçütler
- Türkiye notu

---

## Nasıl tanınır

- Ders programı, "derse kaydol" veya "ilk ders ücretsiz" çağrısı ve bir giriş teklifi ("2 hafta X TL", "ilk ay indirimli").
- Sayfa betiklerinde veya bağlantılarda rezervasyon ve üyelik platformları (orijinal paket Mindbody, Mariana Tek, Zen Planner, Glofox, ABC Fitness, Wellhub ve ClassPass gibi ders toplayıcılarını sayar). `teardown.mjs stack <alan-adı>` ve dışa giden bağlantılara bak.
- Stüdyo başına bir sayfası olan şube bulucu ve franchise markalarda `/franchise` sayfası.
- Uygulama ve koçlukta App Store ve Google Play rozetleri, test tabanlı bir ilk kullanım hunisi ve denemeden aboneliğe geçen bir ödeme duvarı.
- `teardown.mjs detect <alan-adı>` bunları `ExerciseGym`, `HealthClub` ve `SportsActivityLocation` gibi şema türleriyle işaretler.

## Burada büyümeyi ne sürükler

- **Huni giriş teklifidir.** Stüdyolar giriş teklifi hacmiyle ve teklif süresi içinde üyeliğe dönenlerin payıyla yaşar. Fiyat, süre ve ilk dersten sonraki takip her şeyi belirler.
- **Yeni şubeler büyümeyi basamak basamak ekler.** Franchise spor markalarında açılışlar (ve stüdyo açılmadan önceki ön satışlar) eğrinin kendisidir. Ön satış kampanyaları kapılar açılmadan aylar önce kurucu üyelikler satar.
- **Mevsimsellik çok belirgindir.** Ocak, okul açılışı ve yaz öncesi kayıtları sürükler. Harcama ve teklifler bu tarihlerde sıçrar.
- **Elde tutma topluluktur.** İlk 30-60 gündeki katılım kimin kalacağını öngörür. Meydan okumalar, sıralama tabloları ve eğitmen takipçileri hem elde tutar hem tavsiye getirir.
- **Toplayıcıların iki yüzü vardır.** Ders toplayıcıları ve kurumsal üyelik platformları yeni ziyaretçi getirir ve boş yerleri doldurur ama müşteriyi üyelik almamaya da alıştırabilir. Stüdyonun onları nasıl kullandığına bak.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Franchise bilgilendirme belgeleri | ABD eyalet franchise veritabanlarındaki FDD'ler (yalnız ABD'de franchise satan markalar; bkz. [franchise.md](franchise.md)) | Mali performans, yıllara göre açılış, kapanış ve devirler, ücretler ve zorunlu pazarlama harcaması |
| Şube sayısı ve ön satışlar | Şube bulucunun zaman içindeki kayıtları, "yakında" ve ön satış sayfaları | Açılış hızı; her ön satış başlangıcı bir hamle olur |
| Giriş teklifi geçmişi | Fiyat veya giriş sayfasının arşiv kayıtları (`teardown.mjs history <url>` TL'yi okumaz, elle aç) ve `teardown.mjs hero <alan-adı>` ile ana sayfa arşivleri | Teklif fiyatı ve süresindeki değişiklikler, tarihli; her değişiklik bir hamle olur |
| Üyelik fiyatları | Fiyat sayfaları ve fark varsa şube başına fiyatlar | Fiyat kademeleri, ders paketi ve sınırsız üyelik, yerel fiyat testleri |
| ★ İptal şartları | Üyelik sözleşmesi ve SSS sayfaları, arşivli | İhbar süreleri, ücretler ve şubede veya çevrim içi iptal; şikâyetleri ve kaybı etkiler |
| Toplayıcı varlığı | Ders toplayıcılarındaki ve kurumsal üyelik platformlarındaki listeler: hangi şubeler, hangi dersler, kredi fiyatları | Toplayıcılara ne kadar dayandıkları ve hangi pazarlarda |
| Meydan okuma takvimi | Altı haftalık veya 30 günlük meydan okumalar için sosyal medya paylaşımları, etkinlik sayfaları ve e-postalar | Elde tutma ve yeniden kazanma anları, tarihli |
| Stüdyo başına Google İşletme Profili yorumları | Resmî Places API veya elle okuma | Şubeye göre yorum hızı ve eğitmen anışları; sıçramalar hamle olur |
| Eğitmen ve içerik üreticisi varlığı | Eğitmenlerin sosyal medya hesapları ve dersi takip eden kitle | Büyümenin yıldız eğitmenlere bağlı olup olmadığı |
| Kurumsal sağlıklı yaşam anlaşmaları | İş ortağı sayfaları, kurumsal üyelik platformu ve işveren programı listeleri | İşverenin ödediği dağıtım |
| Uygulama mağazası verisi (uygulamalar) | Mağaza sayfası geçmişi ve puanlar (bkz. `pazarlama:uygulama-magazasi`) | Özellik lansmanları, ödeme duvarı değişiklikleri ve puan eğilimi |
| Ücretli sosyal medya teklifleri | `teardown.mjs sc-ads <marka> --domain <alan-adı>` ve reklam kütüphaneleri, mevsime göre | Reklamını yaptıkları giriş teklifleri ve zamanı |

## İçeriden bakmak

Onayla, kullanıcının gerçek kimliğiyle ve kullanıcının belirlediği bir bütçeyle:
- **Gerçek bir giriş dersine kaydol**, yalnız kullanıcı veya ekibi gerçekten katılacaksa. Gelmemek gerçek bir müşterinin yerini alır. Kayıt akışını, hatırlatma iletilerini, dersten sonra stüdyoda yapılan ek satışı ve iki hafta boyunca takibi kaydet.
- **Giriş teklifinden üyeliğe:** Giriş süresi boyunca her e-postayı, SMS'i, WhatsApp iletisini, aramayı ve üyelik teklifini kaydet.
- **İptal testi:** Kullanıcı bir giriş üyeliği aldıysa iptal et; her adımı, elde tutma teklifini ve çevrim içi iptalin mümkün olup olmadığını kaydet.
- **Uygulamalar:** İlk kullanım testini yap, ödeme duvarının ve deneme şartlarının ekran görüntüsünü al, deneme e-postalarını kaydet. Kullanıcı tutmayı onaylamadıkça yenilemeden önce iptal et.
- Üyelerin ders fotoğrafını asla çekme; şubede eğitmen veya üye ayartma. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Üyelik, abonelik ve iptal:** Otomatik yenilenen üyeliklerde açık şartlar, onay ve kolay iptal gerekir; teklifi kopyala, zor iptal akışını değil: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`. Spor salonu üyelik sözleşmelerine özgü kuralları (süre, cayma, iptal) bir hukukçudan teyit et. Markanın kendi sosyal medya hesabındaki fiyatlı paylaşım da reklamdır ve tüm vergiler dâhil toplam fiyatı göstermelidir; Reklam Kurulu bir spor salonu zincirinin "…'den başlayan fiyatlar" paylaşımlarını bu yüzden durdurdu (`references/reklam-ve-etkileyici.md` bölüm 5).
- **Sağlık iddiaları:** Kilo verme ve sağlık sonucu iddiaları kanıt ister: `references/reklam-ve-etkileyici.md`. Orijinal pakete göre Meta ve TikTok reklam politikaları öncesi-sonrası görsellerini kısıtlar; güncel politika sayfasını kontrol et.
- **Uygulamalarda sağlık verisi:** Sağlık verisi toplayan uygulamalar reklam pikselleriyle veri paylaşımında dikkatli olmalı; sağlık verisi KVKK'da özel nitelikli kişisel veri sayılabilir (`references/kvkk.md`).
- **Franchise satışı:** Bkz. [franchise.md](franchise.md).
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Giriş teklifi testi (fiyat, süre, ilk ders biçimi) | `pazarlama:teklif-tasarimi`, `pazarlama:fiyatlandirma` |
| Giriş süresi boyunca e-posta ve SMS ile takip dizisi | `pazarlama:eposta-akislari`, `pazarlama:sms-ve-whatsapp` |
| Yeni şube için ön satış kampanyası | `pazarlama:lansman`, `pazarlama:reklam-yonetimi` |
| Katılımı ve tavsiyeyi artıran meydan okumalar | `pazarlama:tavsiye-programi`, `pazarlama:topluluk-pazarlama` |
| Ders programı ve yorumlarla şube sayfa ailesi | `pazarlama:programatik-seo`, `pazarlama:yapisal-veri` |
| Uyumlu bir iptal akışında elde tutma teklifleri ve dondurma seçeneği | `pazarlama:abone-kaybi` |
| Uygulamada test tabanlı ilk kullanım ve ödeme duvarı | `pazarlama:ilk-kullanim`, `pazarlama:odeme-duvari` |

## Sorulacak ölçütler

- **Giriş teklifi dönüşümü:** giriş teklifi alanların süre içinde üyeye dönen payı.
- **Giriş satışı ve üye başına maliyet:** kanala göre.
- **İlk 30 gün katılımı:** yeni üye başına ziyaret; kaybın öncü sinyali.
- **Aylık kayıp ve ortalama üyelik süresi.**
- **Toplayıcı payı:** ziyaret ve gelirin toplayıcı platformlardan gelen payı.
- **Şube başına gelir ve açılıştaki ön satış sayısı.**
- **Denemeden ücretliye (uygulamalar):** dönüşen denemelerin payı ve ikinci ay elde tutma.

## Türkiye notu

- **Nereye bakılır:** Google Haritalar'da şube yorumları, Şikayetvar'da üyelik iptali ve ücret şikâyetleri (zayıf nokta kaynağı, bkz. [../zayif-noktalar.md](../zayif-noktalar.md)), Instagram'daki stüdyo ve eğitmen hesapları, kurumsal üyelik platformlarındaki şube listeleri.
- **Takvim:** Ocak, yaz öncesi (nisan-mayıs) ve eylül kayıt dönemleri; Ramazan ayında ders saatleri ve talep değişebilir.
- **Tipik kanallar:** Instagram ve TikTok, eğitmenlerin kişisel hesapları, WhatsApp ile kayıt ve hatırlatma, şirketlere kurumsal üyelik teklifleri.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (otomatik yenileme yasaları, eyalet spor kulübü yasaları, sağlık verisi ihlal bildirimi kuralı, franchise kuralları) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/fitness-wellness.md) (İngilizce) ve o ülkedeki bir hukukçu.
