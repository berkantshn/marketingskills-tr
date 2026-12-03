# İçerik Türüne Göre Yapay Zekâ SEO'su

Belirli içerik türlerini yapay zekâ aramasında kaynak gösterilmeye hazırlamak için taktikler. Bu taktikler Google dışındaki motorlarda (ChatGPT, Claude, Perplexity, Copilot) işe yarar ve Google AI Overviews / AI Mode'a zarar vermez.

Genel strateji için [SKILL.md](../SKILL.md).

---

## SaaS ve abonelik ürün sayfaları

**Hedef:** "[Kategori] nedir?" ve "En iyi [kategori] hangisi?" sorularında kaynak gösterilmek. (Gerçekçi hedef kaynak gösterilmektir; cevapta *tavsiye edilmek* site dışı ortak söyleme bağlıdır, bkz. [kaynak-ve-tavsiye.md](kaynak-ve-tavsiye.md).)

**Optimize et:**
- İlk paragrafta net ürün tanımı (ne yapar, kimin için)
- Özellik karşılaştırma tabloları (rakip markalarına göre değil, kategoriye ve seçenek türlerine göre; Türkiye'deki kitleye yönelik sayfada rakip adı geçmez)
- Belirli ölçüler ("saniyede 10.000 işlem", "çok hızlı" değil)
- Sayılarla müşteri sayısı veya sosyal kanıt (kanıtlanabilir olmalı)
- Fiyat şeffaflığı: görünür fiyatı TL ve KDV dâhil mi hariç mi açıkça yaz; ajanların sayfayı çizmeden okuyabilmesi için bir `/pricing.md` dosyası ekle (SKILL.md'deki makinece okunabilir dosyalar bölümü)
- Türkiye'ye özgü alıcı soruları: e-fatura/e-arşiv entegrasyonu, Türkçe destek, verinin nerede tutulduğu, TL ile ödeme ve fatura
- Alıcının sık sorularına cevap veren SSS bölümü

### `/pricing.md` örneği

Sitenin kökünde, ajanların sayfayı çizmeden okuyabileceği düz bir fiyat dosyası:

```markdown
# Fiyatlar — [Ürün Adı]

Tüm fiyatlar TL ve KDV dâhildir. Son güncelleme: [AAAA-AA-GG]

## Ücretsiz
- Fiyat: 0 TL
- Sınırlar: ayda 100 e-fatura, 1 kullanıcı
- Özellikler: temel şablonlar, API erişimi

## Pro
- Fiyat: aylık ödemede ayda [tutar] TL; yıllık ödemede ayda [tutar] TL (yılda [tutar] TL peşin)
- Sınırlar: ayda 2.000 e-fatura, 5 kullanıcı
- Özellikler: özel alan adı, raporlar, öncelikli destek

## Kurumsal
- Fiyat: teklifle; /iletisim sayfasından satış ekibine yaz
- Sınırlar: sınırsız
- Özellikler: tek oturum açma (SSO), hizmet seviyesi sözleşmesi (SLA), özel müşteri temsilcisi
```

- Birimleri tutarlı yaz (aylık/yıllık, kullanıcı başı/sabit), fiyatın KDV dâhil olup olmadığını belirt
- Yalnız özellik adlarını değil, somut sınır ve eşikleri yaz; her pakette nelerin olduğunu listele, yalnız farkları değil
- Güncel tut: eskimiş fiyat dosyası hiç olmamasından kötüdür; fiyat sayfasındaki tutarla aynı olsun
- Site haritasından ve fiyat sayfasından bağlantı ver
- Mobil uygulamada mağaza fiyatı ülkeye göre değişebilir; dosyada Türkiye fiyatını ve hangi mağaza için geçerli olduğunu yaz

---

## Blog içeriği

**Hedef:** Alanındaki konularda otoriteli kaynak olarak gösterilmek.

**Optimize et:**
- Her yazıda tek net hedef soru (başlık soruya uysun)
- "Nedir" soruları için ilk paragrafta tanım
- Özgün veri, araştırma veya uzman alıntısı
- Görünür "Son güncelleme" tarihi
- Uzmanlığı belli yazar biyografisi
- İlgili ürün ve özellik sayfalarına iç bağlantı
- Türkçe içerik açığı olan konuları öne al: İngilizcede bol, Türkçede zayıf kaynak olan sorularda Türkçe birincil kaynak ol (SKILL.md'deki "Türkçe içerik açığı")

---

## Karşılaştırma ve alternatif sayfaları

**Hedef:** "[X] mi [Y] mi?", "[X] alternatifleri" ve "en iyi [kategori]" sorularında kaynak gösterilmek.

**Türkiye'deki kitle için önce bunu oku:** Kendi sitende ürününü öne çıkaran "en iyi X" listesi, "Biz vs X" veya "X alternatifi" sayfası ticari reklamdır; karşılaştırmalı reklamda rakibin adı, markası, logosu, ticaret unvanı ve diğer ayırt edici unsurları yer almaz. Bu sorulara rakip adı geçmeyen sayfalarla karşılık ver: seçenek türlerini anlatan anonim karşılaştırma, "[kategori] seçerken N ölçüt" rehberi, türe göre geçiş rehberi. Takas: bu sayfalar "X alternatifi" sorgusunda doğrudan eşleşmez, kategori ve sorun sorgularını yakalar. Strateji, anonim tablo örneği ve rehber iskeleti: [turkiye-karsilastirma-stratejisi.md](turkiye-karsilastirma-stratejisi.md).

**Optimize et:**
- Yalnız metin değil, yapılandırılmış karşılaştırma tabloları; Türkiye'deki kitlede sütunlar rakip markaları değil seçenek türleri ("masaüstü programlar", "bulut tabanlı abonelikler")
- Adil ve dengeli anlatım (orijinal pakete göre yapay zekâ açıkça taraflı karşılaştırmaları geri plana atıyor); rakip ve türler, söylenen doğru olsa bile kötülenmez
- Puan veya değerlendirmeli belirli ölçütler; sıralama veya puan veriyorsan ölçütü sayfada açıkla
- Güncel fiyat ve özellik bilgisi (tarihiyle; fiyat TL ve vergiler dâhil)
- Kendi ürününün kimin için uygun olmadığını dürüstçe yaz
- Her bilgi doğru, doğrulanabilir ve tipik olmalı; ölçülebilir üstünlük iddiası bağımsız kuruluş belgesi ister. Ürünü bir markanın "muadili" diye sunma; uyumluluk gerekiyorsa "X ile uyumludur" gibi kullanım amacını belirten ifade daha güvenlidir. Ticari bağı gizleyip tarafsız inceleme gibi sunmak örtülü reklamdır (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` bölüm 3, 4 ve 10; hukuki tavsiye değildir)
- Rakip adlı biçimler ("X alternatifi", "Biz vs X", "X vs Y") yalnız yurt dışı pazara yazılan sayfalar için; o ülkenin kuralları geçerlidir, yayından önce o ülkenin hukukunu bilen bir hukukçuya göster, rakip logosunu hiçbir sayfada kullanma
- Bu sayfaları kurmak için `pazarlama:karsilastirma-sayfalari` (Türkiye'deki kitle için Biçim 0); ChatGPT'de bu biçimin gerilemesi için [bicim-oynakligi.md](bicim-oynakligi.md)

---

## Sektör ve segment sayfaları

**Hedef:** İstem bir sektör veya şirket büyüklüğü adı verdiğinde tavsiye edilmek ("e-ticaret için e-posta pazarlama yazılımı", "restoranlar için ön muhasebe programı", "kurumsal [kategori]"). Modeller markaları giderek segmentlere ayırıyor ve cevapları kişiselleştiriyor; genel bir sayfa, rakibin segment sayfasına kaybedebilir.

**Optimize et:**
- Gerçekten hizmet verdiğin her temel sektör veya segment için bir sayfa; sektöre özgü iş akışları, entegrasyonlar, mevzuat ve müşteri kanıtıyla
- Temel segmentlerle başla. Her sayfa segmente özgü gerçek değer katıyorsa çok sayfa sorun değildir; yalnız sektör adını değiştiren şablon sayfalar ölçekli içerik politikasının hedefidir (`pazarlama:programatik-seo`)
- Üçüncü taraf profillerindeki segment diliyle uyumlu ol (konumlandırma ve ortak söylem için [konumlandirma-ve-ortak-soylem.md](konumlandirma-ve-ortak-soylem.md))

---

## Dokümantasyon ve yardım içeriği

**Hedef:** "[Ürünün] ile [X] nasıl yapılır?" sorularında kaynak gösterilmek.

**Optimize et:**
- Numaralı listelerle adım adım biçim
- Gerekirse kod örnekleri
- Açıklayıcı alt metinli ekran görüntüleri (adımlar yalnız görselde değil, metinde de yazsın)
- Net ön koşullar ve beklenen sonuçlar
- Türkçe arayüz kullanılıyorsa menü ve düğme adlarını arayüzdeki Türkçe adlarıyla yaz
- Yardım içeriğini giriş duvarının arkasına koyma; yapay zekâ kapalı içeriği okuyamaz

---

## Mobil uygulama sayfaları

**Hedef:** "En iyi [kategori] uygulaması hangisi?", "[Uygulama] güvenilir mi?", "[Uygulama] ücretli mi?" sorularında kaynak gösterilmek ve tavsiye edilmek.

**Optimize et:**
- Uygulamanın tanıtım sayfası web'de dizine açık olsun; uygulama mağazası sayfası tek kaynak olmasın
- Ne yaptığı, kimin için olduğu, hangi platformlarda olduğu ilk paragrafta
- Ücretsiz ve ücretli özellikler, abonelik fiyatları (mağazadaki TL fiyatla aynı) ve deneme süresi metinde açıkça
- Gizlilik, veri kullanımı ve hesap silme bilgisi kolay bulunur bir sayfada
- Mağaza yorumlarına cevap ver; modeller mağaza yorumlarını da okuyabilir
- Mağaza sayfası metni için `pazarlama:uygulama-magazasi`

---

## Yerel işletme ve e-ticaret (Google'ın vurgusu)

Google'ın yapay zekâ özelliklerine göre Merchant Center (feed'leri dâhil) ve Google İşletme Profili, ürün ve hizmetlerin yapay zekâ cevaplarında görünmesine yardım edebilir ([optimizasyon rehberi](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), İngilizce).

- **Merchant Center feed'leri:** Stok, fiyat (TRY, KDV dâhil) ve özellikler güncel ve sitedeki ürün sayfasıyla aynı (`pazarlama:yapisal-veri`)
- **Google İşletme Profili:** Çalışma saatleri, hizmetler, fotoğraflar, gönderiler eksiksiz; sorular cevaplanmış (`pazarlama:seo-denetimi` → `references/yerel-seo.md`)
- **Yorumlar:** Yakın tarihli ve yeterli sayıda; yorumlara cevap vermek işletmenin etkin yönetildiğini gösterir. Yorum isteme ve yorum karşılığı teşvik kuralları için `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir)
- **Şikayetvar:** Markanın sayfasını sahiplen, şikâyetleri çözüp herkese açık cevapla; Türkçe "[marka] güvenilir mi" sorularında bu sayfaların çıkıp çıkmadığını kendi testinde kontrol et
- **Pazaryerleri:** Trendyol, Hepsiburada, n11 ve Amazon.com.tr'deki ürün kartları ve mağaza sayfaları da yapay zekâ cevaplarında kaynak olabilir; ürün adı, özellikler, fiyat ve kargo bilgisi kendi sitenle tutarlı olsun (`pazarlama:pazaryeri-listeleme`)
- **Hizmet bölgesi işaretlemesi:** Yerel hizmetlerde hizmet verilen il ve ilçeler
- **Business Agent:** Google'ın rehberine göre işletme türüne göre düşünülebilecek, müşteriyle sohbet eden bir deneyim; Türkiye'de kullanılabilirliği değişebilir, resmî sayfayı kontrol et

Yapay zekâ alışveriş yüzeylerinin (ChatGPT Shopping, ajanla satın alma) ürününe uyup uymadığı ve ürün verisi denetimi: [cok-dilli-ve-alisveris.md](cok-dilli-ve-alisveris.md).
