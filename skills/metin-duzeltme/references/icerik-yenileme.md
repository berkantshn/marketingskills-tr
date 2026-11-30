# İçerik Yenileme

Düzeltme yalnız yeni metin için değildir. Yayındaki sayfa ve yazılar zamanla eskir: güncelliğini yitirmiş istatistikler, bayatlamış örnekler, kaymış marka sesi, kaçırılmış arama fırsatları. İçerik yenileme, aynı düzeltme titizliğini zaten yayımlanmış içeriğe uygular.

## Ne zaman yenilenir

- Eskiden iyi performans gösteren bir sayfanın **trafiği düşüyorsa**
- **İstatistik veya veriler** 12 aydan eskiyse
- **Ürün değiştiyse:** özellikler, fiyat veya konumlandırma artık uyuşmuyorsa
- **Rakipler** aynı konudaki içeriklerini güncellediyse
- **Yapay zekâ aramalarında görünürlük** önemliyse: eskimiş içerik daha az kaynak gösterilir (`pazarlama:yapay-zeka-seo`, henüz yayımlanmadıysa orijinal paketteki `ai-seo`)
- **TL fiyat veya tutar** içeriyorsa: enflasyon nedeniyle bu sayfalar diğerlerinden hızlı eskir

## İçerik yenileme kontrol listesi

1. **Güncellik turu:** Bütün tarihleri, istatistikleri ve örnekleri güncelle. "2024'te" gibi ifadeleri güncel veriyle değiştir. Artık olmayan özelliklere veya araçlara yapılan atıfları kaldır. TL tutarlarını kontrol et; kalıcı içerikte oran veya göreli ifade tercih et, mutlak tutar gerekiyorsa tarih notu düş ("Kasım 2026 itibarıyla").
2. **Doğruluk turu:** Bütün iddiaların hâlâ doğru olduğunu doğrula. Bağlantı verilen kaynakların hâlâ yayında olduğuna bak. Fiyat ve özellik anlatımının bugünkü durumla uyuştuğunu teyit et. Eski bir kampanya, indirim veya "önceki fiyat" ifadesi kaldıysa kaldır ya da güncelle (indirim duyurusu kuralları için `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`; hukuki tavsiye değildir).
3. **Ses turu:** Ton bugünkü marka sesine uyuyor mu? Eski içerik çoğu zaman şirketin daha erken bir dönemini yansıtır. Hitap (sen / siz) sonradan değiştiyse eski yazılarda da güncelle.
4. **SEO turu:** Bu konudaki arama niyeti değişti mi? Cevaplanacak yeni anahtar kelimeler veya sorular var mı? Türkçe karakterli ve karaktersiz aramaları ("kadın bot" / "kadin bot") birlikte düşün. "Son güncelleme: [tarih]" bilgisini görünür bir yere koy; tarihi TDK'ye göre yaz ("30 Kasım 2026" veya "30.11.2026").
5. **Kanıt turu:** İlk yayından sonra ortaya çıkan daha yeni müşteri yorumları, vaka örnekleri veya veriler eklenebilir mi?
6. **Yapı turu:** İçeriği taramayı kolaylaştıran karşılaştırma tabloları, SSS bölümleri veya başka biçimler ekle.

Yenilenen metnin tamamını SKILL.md'deki yapay zekâ kokusu kontrolünden ve TDK yazım turundan da geçir; eski içerik çoğu zaman yazım tutarsızlıkları taşır.

## Düzeltmeden önce: boşluğu bul

Sıralamada olan bir sayfanın yenilenmesi arama sonuçları sayfasından başlamalı. Cevaplanacak ilk soru, üstteki sayfaların neden kazandığıdır.

1. **Yazının ana sorgusu için sonuç sayfasını oku.** Baskın biçimi (liste, rehber, araç, karşılaştırma), sonuç sayfasının üstündeki kısa cevap kutusunu (featured snippet) ve biçimini, ilgili sorular kutusundaki soruları (People Also Ask) ve ilgili aramaları not al. Sorgunun Türkçe karaktersiz yazılışında sonuçların değişip değişmediğine de bak.
2. **Beş rakip seç:** ilk üç sonuç, artı yakınında sıralanan doğrudan bir rakip veya yakın zamanda güncellenmiş bir sayfa.
3. **Kapsamı haritala.** Her sayfanın ele aldığı alt konuları basit bir tabloda listele; ilk sütun senin yazın olsun:

| Alt konu / öğe | Senin yazın | Rakip 1 | Rakip 2 | Rakip 3 | Rakip 4 | Rakip 5 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| [Alt konu A] | ✗ | ✓ | ✓ | ✓ | ✓ | — |
| Karşılaştırma tablosu | ✗ | ✓ | — | ✓ | — | — |
| Bu yılın verisi | ✗ | ✓ | ✓ | — | ✓ | ✓ |

4. **Eksikleri kaç rakibin kapsadığına göre sırala:**
   - **Beklenen** (5 rakipten 4-5'i): Arayan bunun orada olduğunu varsayar. Ekle.
   - **Yaygın** (2-3): Okuruna yarıyorsa ekle.
   - **Ayırt edici** (1): Yalnız gerçekten işe yarıyorsa ekle; tek bir sayfayı kopyalamak için değil.
   - **Kapsanmamış** (0): Kimsenin girmediği açı. Kaynak gösterilmeye değer sonuç olmak için en iyi şansın.
5. **Kapsamı eşitle.** Rakiplerin kelime sayısını önemseme. Önemli boşlukları kapat ve okurun sorusu cevaplandığında dur.

Yeniden yazmadan önce boşluk tablosunu ve önerilen ana hattı göster. Her bölümü **Koru**, **Düzelt** veya **Yeni** diye işaretle, 2-3 başlık seçeneği öner (başlık etiketleri için `pazarlama:seo-denetimi`, henüz yayımlanmadıysa orijinal paketteki `seo-audit`) ve onay bekle. Sıralama veya trafik sonucu vaat etme.

## İşe yarayanı koru

Sıralamada olan bir sayfa korunmaya değer sinyaller taşır:
- **URL'yi koru.** Değişmesi şartsa eskisini kalıcı yönlendirmeyle (301) yeni adrese bağla.
- **Başka sayfaların bağlantı verdiği başlık bağlantılarını** (anchor) ve kendi sorgularında sıralanan bölümleri koru (sayfanın sorgu listesine Search Console'da bak).
- **Sesi koru.** Yenilenmiş yazı başka biri yazmış gibi okunmamalı.
- **Güncellemeyi göster:** görünür bir "Son güncelleme" tarihi ve her istatistiğin yanında yılı.

Yenilenen içeriği yayımlayacak kişiye teslim ederken şunları ekle: yeni meta açıklama, eklenecek yapısal veri türleri (`pazarlama:yapisal-veri`, henüz yayımlanmadıysa orijinal paketteki `schema`), yazıya ve yazıdan verilecek iç bağlantılar, gereken görseller veya ekran görüntüleri ve URL planı.

## Yenile mi, baştan mı yaz?

| İşaret | Yapılacak |
|---|---|
| Ana mesaj geçerli, ayrıntılar eskimiş | Yenile (olguları, istatistikleri, örnekleri güncelle) |
| Marka sesi belirgin biçimde değişmiş | Yenile ve sesi yeniden yaz |
| Konunun açısı veya kitlesi değişmiş | Baştan yaz (`pazarlama:metin-yazarligi`) |
| Sayfa yapısı bugünkü arama niyetine uymuyor | Baştan yaz (`pazarlama:metin-yazarligi`) |
| Yalnız istatistik, fiyat ve bağlantı güncellemesi gerekiyor | Hafif yenileme |

## Yenileme sıklığı

- **Fiyat ve ürün sayfaları:** Her çeyrek ve fiyat ya da özellik her değiştiğinde. TL fiyat taşıyan sayfalarda fiyat değişikliğini bekleme, takvime bağla.
- **Yüksek trafikli blog yazıları:** Altı ayda bir
- **Karşılaştırma ve alternatif sayfaları:** Üç-altı ayda bir (rakipler hızlı değişir)
- **Kalıcı rehberler:** Yılda bir; trafik daha erken düşerse daha sık
- **Düşük trafikli sayfalar:** Yalnız trafik verisi bir fırsat gösterdiğinde
- **Kampanya ve sezon içerikleri** (Ramazan Bayramı, Kurban Bayramı, Efsane Cuma / Black Friday, 11.11, Yılbaşı, Anneler Günü): Bir sonraki dönemden önce; tarih, fiyat ve koşulları yeniden yaz, geçen yılın kampanya metnini olduğu gibi yayımlama
