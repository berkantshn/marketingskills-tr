# İl ve İlçe Sayfalarını Ölçeklemek

Konum kalıbının ("[il/ilçe] [hizmet]") Türkiye'deki uygulaması. Hiyerarşi ve iç bağlantı kararları `pazarlama:site-mimarisi` ("İl ve ilçe sayfaları" bölümü), yerel sayfanın içeriği ve Google İşletme Profili `pazarlama:seo-denetimi` → `references/yerel-seo.md` ve `references/yerel-seo-sayfalar-ve-olcum.md` içindedir. Bu dosya o kararlardan sonra gelen işi anlatır: veri modeli, benzersizlik kaynakları, kademeli yayın ve başlık kalıpları.

## İçindekiler
- 1. Önce karar: hangi yerler sayfa hak ediyor
- 2. Veri modeli
- 3. Sayfayı benzersiz kılan veriler
- 4. Türkiye'ye özgü veri tuzakları
- 5. Başlık ve URL kalıpları
- 6. Kademeli yayın
- 7. Yapısal veri ve ölçüm

---

## 1. Önce karar: hangi yerler sayfa hak ediyor

Google'ın [spam politikaları](https://developers.google.com/search/docs/essentials/spam-policies#doorway-abuse) (İngilizce) belirli bölge veya şehirleri hedefleyip kullanıcıyı tek bir sayfaya yönlendiren sayfaları kapı sayfası (doorway) örneği olarak sayar. 81 il ve bütün ilçeler için aynı metni çoğaltmak bu örneğe doğrudan uyar. Bu yüzden önce her yer için şu üç sorudan en az birine "evet" cevabı ara:

1. **Orada gerçek bir varlığın var mı?** Şube, mağaza, depo, ekip, anlaşmalı servis noktası.
2. **Orada gerçekten hizmet veriyor musun ve bu hizmetin o yere özgü bir yanı var mı?** Servis süresi, yol ücreti, randevu günleri, kapsam sınırı.
3. **O yer için gösterebileceğin gerçek veri var mı?** Orada tamamlanmış işler, o bölgeden izinli müşteri yorumları, bölgeye özgü fiyat veya stok.

Cevap üçünde de "hayır" ise o yer için ayrı sayfa açma; "Hizmet bölgelerimiz" gibi tek bir dürüst kapsam sayfasında listele. Mahalle düzeyine yalnız mahalle başına gerçek veri varsa in (ör. emlak ilanları, teslimat süreleri); aksi hâlde kapı sayfası riski en yüksek düzey budur.

## 2. Veri modeli

Her satır bir sayfadır. Önerilen sütunlar:

| Sütun | Örnek | Not |
|---|---|---|
| `il` | Ankara | Resmî yazılış (şapkalı harfler dâhil, ör. "Hakkâri"); sette tek biçim |
| `ilce` | Gölbaşı | Boşsa il sayfası |
| `il_slug`, `ilce_slug` | `ankara`, `golbasi` | `pazarlama:seo-denetimi` → `references/turkce-seo.md` yöntemiyle |
| `bulunma_hali` | Gölbaşı'nda | [turkce-sablon-dili.md](turkce-sablon-dili.md) ile hesaplanıp bir kişi tarafından onaylanmış |
| `iyelikli` | evet | "Beyoğlu", "Gölbaşı", "Eminönü" gibi adlar için |
| `varlik_turu` | şube / hizmet bölgesi / yok | 1. bölümdeki karar |
| `adres`, `telefon`, `calisma_saatleri` | | Yalnız gerçek şube için; Google İşletme Profili ile aynı |
| `servis_suresi`, `yol_ucreti` | "Aynı gün", "Ücretsiz" | Bölgeye özgü bilgi; tarihle güncel tut |
| `tamamlanan_is_sayisi` | | Gerçek kayıttan; uydurma veya tahmin yazma |
| `yorumlar` | | İzinli ve o bölgeden; bkz. 3. bölüm |
| `veri_tarihi` | 2026-11 | Sayfada "son güncelleme" olarak da gösterilebilir |
| `yayin_durumu` | dizine aç / `noindex` / taslak | Verisi zayıf satırlar yayına girmez |

İl ve ilçe listesini resmî bir kaynaktan al, kaynağı ve çekiliş tarihini not et; ilçe adları ve sınırları zaman içinde değişebilir.

## 3. Sayfayı benzersiz kılan veriler

| Veri | Örnek kullanım | Dikkat |
|---|---|---|
| Şube bilgisi | Adres metin olarak, harita, yol tarifi (metro, metrobüs, otobüs durağı), otopark | Var olmayan bir şubeyi ima etme |
| Servis ve teslimat | "Kadıköy'e servis genellikle aynı gün" | Gerçek ortalamadan; değişirse güncelle |
| Bölgeye özgü fiyat | Yol ücreti, bölge farkı | Fiyat TL ve vergiler dâhil; `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (fiyat bölümü) |
| Tamamlanan işler | "Bu ilçede son 12 ayda yapılan kurulumlar" ve fotoğraflar | Müşterinin adresini, yüzünü, plakasını gösterme; izin ve kişisel veri için `references/kvkk.md` |
| Müşteri yorumları | O bölgeden, izinli, doğrulanmış yorumlar | Seçilmiş yorumların genel tabloyu yansıtması gerekir: `references/reklam-ve-etkileyici.md` (tüketici yorumları bölümü). Hukuki tavsiye değildir |
| Yerel ekip | Bölgeden sorumlu ekip veya usta | Çalışanın adı ve fotoğrafı da kişisel veridir |
| Yerel soru-cevap | O bölgeden gerçekten gelen sorular | Uydurma SSS yazma |

**Değişken testi:** Rastgele iki ilçe sayfasında il ve ilçe adını karart; kalan metin aynıysa o sayfalar henüz yayına hazır değildir.

## 4. Türkiye'ye özgü veri tuzakları

- **Aynı adlı ilçeler:** "Yenişehir" Bursa, Diyarbakır ve Mersin'de ilçe adıdır. Slug'ı il ile kur (`/bursa/yenisehir`), başlıkta da gerektiğinde ili yaz ("Yenişehir, Bursa").
- **"Merkez" ilçe:** Birçok ilde merkez ilçenin adı "Merkez"dir; "Merkez Klima Servisi" başlığı anlamsızdır. Bu satırlarda il adını kullan ("Bolu Merkez" veya yalnız "Bolu"). "Bolu klima servisi" araması hem ili hem merkezi kapsar; il sayfası ile Merkez ilçe sayfasını aynı sorgu için iki ayrı sayfa yapma.
- **Büyükşehirler:** İstanbul, Ankara, İzmir gibi büyükşehirlerde il adını taşıyan bir ilçe yoktur; il sayfası ilçelere dağıtan bir merkez sayfadır, ilçe sayfalarının kopyası olmamalı.
- **Ekli ve eksiz sorgular:** "ankara nakliyat", "ankarada nakliyat", "ankara'da nakliyat" tek sorgu ailesidir; tek sayfa.
- **Karaktersiz yazımlar:** "eskisehir", "uskudar", "sisli" gibi aramalar için ayrı sayfa veya sayfa içine karaktersiz metin ekleme (`references/turkce-seo.md`).
- **Site içi arama ve formlar:** İl/ilçe seçicisi karaktersiz yazımla da bulmalı ("Eskisehir" → "Eskişehir"); bkz. `pazarlama:donusum-optimizasyonu` → `references/odeme-sayfasi.md`.

## 5. Başlık ve URL kalıpları

| Öğe | Önerilen kalıp | Örnek |
|---|---|---|
| Title | `[İlçe] [Hizmet] \| [Marka]` | Kadıköy Klima Servisi \| Marka |
| H1 | `[İlçe] [Hizmet]` veya onaylı ek sütunuyla doğal cümle | Kadıköy'de Klima Servisi |
| Meta description | Onaylı ek sütunuyla, sayfaya özgü bir veriyle | Kadıköy'de klima servisi genellikle aynı gün; yol ücreti yok. |
| URL | `/[hizmet]/[il]/[ilce]` veya `/hizmet-bolgeleri/[il]/[ilce]` | `/klima-servisi/istanbul/kadikoy` |

Title'da yalnız o bölgede gerçekten hizmet veriyorsan ilçe adını kullan (`pazarlama:seo-denetimi` → `references/title-etiketleri.md`). Hiyerarşinin ayrıntısı `pazarlama:site-mimarisi`'nde.

## 6. Kademeli yayın

1. Talebi ve verisi en güçlü yerlerle başla (gerçek şubeler, en çok iş yapılan ilçeler). Orijinal paket ilk parti için 20-50 sayfa önerir.
2. Dizine eklenme ve sıralamayı birkaç hafta izle (Search Console → Sayfa dizine ekleme ve Performans raporları).
3. İlk partideki sayfalar dizine girmiyor veya gösterim almıyorsa ölçeklemeden önce şablonu ve veriyi güçlendir.
4. Yeni yerleri yalnız 1. bölümdeki ölçütü karşıladıklarında ekle. Verisi zayıflayan sayfayı (şube kapandı, hizmet bitti) güncelle, birleştir veya kaldır; kaldırılan sayfadan en yakın üst sayfaya 301 ver.

## 7. Yapısal veri ve ölçüm

- **LocalBusiness** işaretlemesi yalnız gerçek, müşteri kabul eden konumlar içindir; hizmet bölgesi sayfasına sahte adres koyma. Türkiye adres biçimi ve örnekler: `pazarlama:yapisal-veri` ("Yerel işletme ve Türkiye adresi" bölümü).
- **BreadcrumbList:** `Ana sayfa > Hizmet bölgeleri > İstanbul > Kadıköy`.
- **Ölçüm:** Konum sayfalarında asıl dönüşüm çoğu zaman telefon ve WhatsApp tıklamasıdır; bunları olay olarak ölç (`pazarlama:analitik`). Sayfa bazında dönüşüm, hangi konumların gerçekten iş getirdiğini gösterir ve 6. bölümdeki budama kararını besler.
