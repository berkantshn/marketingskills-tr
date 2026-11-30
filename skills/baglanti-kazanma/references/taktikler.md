# Bağlantı Kazanma Taktikleri

SKILL.md'deki tablodaki her taktiğin oyun planı: hedefler nasıl bulunur, ne gönderilir, nelere dikkat edilir. Erişim şablonları [aday-bulma-ve-erisim.md](aday-bulma-ve-erisim.md), Türkiye'ye özgü kaynaklar (medya, oda ve dernek, üniversite, belediye, yerel rehber) [turkiye-baglanti-kaynaklari.md](turkiye-baglanti-kaynaklari.md) dosyasında.

## İçindekiler
- Bağlantısız anılmaları geri kazanma
- İş ortağı, entegrasyon, müşteri ve tedarikçi sayfaları
- Taşınmış, kırık ve yönlendirilmiş bağlantılar
- "En iyi X" listelerine girmek
- Kaynak ve araç sayfaları
- Kırık bağlantı değiştirme
- Uzman katkısı ve konuk yazılar
- Devredilen taktikler: PR, podcast, rehberler, yorumlar, topluluklar

---

## Bağlantısız anılmaları geri kazanma

Markanı, ürününü, kurucunu veya verini adıyla anıp bağlantı vermeyen siteler. Yazar senin konuyla ilgili olduğuna zaten karar vermiş; istek küçük.

**Bul:**
- Markayı tırnak içinde, kendi alan adın hariç ara: `"marka adı" -site:alanadin.com`
- Türkçe karakterli adlarda karaktersiz yazımı da ara: `"Çiğdem Kahve"` ve `"Cigdem Kahve"` ayrı sonuç verebilir. Karaktersiz arama kuralları için `pazarlama:seo-denetimi` (bkz. `references/turkce-seo.md`).
- Aynısını ürün adları, kurucunun adı ve veri çalışmalarının başlıkları için tekrarla
- Bir anılma izleme aracı veya Ahrefs ya da Semrush'taki anılma raporunu kullan, sana bağlantı vermeyen sayfalara filtrele
- Kullanıcının yapay zekâ istemlerini çalıştır, motorların kaynak gösterdiği üçüncü taraf sayfaların seni bağlantısız anıp anmadığına bak

**Ele:** Forum mesajlarını, kazınmış kopyaları ve seni olumsuz anan sayfaları atla (olumsuz anılmada önce cevap verip vermeyeceğine karar verilir; şikâyet sitelerindeki cevap süreci için `pazarlama:pazarlama-mevzuati`, bkz. `references/reklam-ve-etkileyici.md`).

**İste:** Anılma için tek satırlık teşekkür, seni anan cümlenin kendisi ve okura en çok yarayacak URL. Bu çoğu zaman ana sayfa yerine belirli bir sayfadır.

Yapay zekânın kaynak gösterdiği sayfalardaki anılmalar, yazar bağlantı eklemeyi reddetse bile sayılır. Bunları yapay zekâ görünürlüğü kazanımı olarak kaydet.

## İş ortağı, entegrasyon, müşteri ve tedarikçi sayfaları

Alabileceğin en ilgili bağlantılar ve en kolayları, çünkü zaten bir iş ilişkisi var.

- **Entegrasyon ortakları:** Çoğunun bir entegrasyon rehberi veya uygulama mağazası listesi vardır. Liste kaydını, bir ortak sayfasını ve entegrasyonun kurulduğu yardım belgesinde bir anılmayı iste. Türkiye'de tipik ortaklar: e-ticaret altyapıları, pazaryeri entegratörleri, kargo ve ödeme kuruluşları, e-Fatura entegratörleri, muhasebe yazılımları. Hangisinin ortak sayfası olduğunu kendi sitelerinden kontrol et.
- **Teknoloji tedarikçileri:** Birçok araç müşterilerini vaka çalışmalarında veya "bununla yapıldı" sayfalarında gösterir. Vaka çalışması öner.
- **Müşteriler:** Kullandığı araçları yayımlayan veya nasıl çalıştığını anlatan müşteriler bağlantı verebilir. Memnun olanlardan iste ve yalnız bir kez iste. Müşterinin adını ve logosunu kendi sitende kullanacaksan izin al (KVKK ve marka için `pazarlama:pazarlama-mevzuati`, bkz. `references/kvkk.md`; hukuki tavsiye değildir).
- **Ajanslar ve danışmanlar:** Ürünü müşterilerine kuranların çoğu zaman bir araçlar veya iş ortakları sayfası olur.
- **Sponsor olduğun veya konuştuğun etkinlikler:** Sponsorları ve konuşmacıları listeler. Bağlantının işe yarar bir sayfaya gittiğini kontrol et. Ücretli sponsorluk karşılığındaki bağlantı ücretli bağlantıdır; `sponsored` olması gerekir.

Gerçek ortaklar arasındaki karşılıklı bağlantılar normaldir. Yalnız bağlantı takası için kurulan bir ortak sayfası normal değildir (bkz. [risk-ve-politika.md](risk-ve-politika.md)).

Örnekler: Bir e-ticaret altyapısı kullanan kozmetik markası, altyapının "başarı hikâyeleri" sayfası için vaka çalışması önerir. Bir ön muhasebe SaaS'ı, entegre olduğu e-Fatura entegratörünün çözüm ortakları sayfasına girer. Bir fitness uygulaması, birlikte çalıştığı spor salonu zincirinin "dijital üyelik" sayfasında anılır.

## Taşınmış, kırık ve yönlendirilmiş bağlantılar

Zaten kazanılmış ama kaybedilmekte olan bağlantılar.

1. Geri bağlantılarını dışa aktar ve 404 dönen veya yönlendirme zinciri olan hedef URL'lere filtrele.
2. Her ölü URL'yi en yakın canlı karşılığına 301 ile yönlendir. Erişim yapmadan değerin çoğunu geri kazanır.
3. Yönlendirmeye giden değerli bağlantılar için siteden URL'yi doğrudan güncellemesini iste.
4. Her site taşımasından veya URL değişikliğinden sonra bu kontrolü yeniden çalıştır. Taşımalar, çoğu erişim kampanyasının kazandırdığından fazla bağlantı kaybettirir. Türkçe karakterli slug'ları değiştirirken (ör. `/urunler/cay` ile `/ürünler/çay`) eski adreslerin hepsini yönlendir; slug kuralları için `pazarlama:seo-denetimi` (bkz. `references/turkce-seo.md`), taşıma için `pazarlama:site-mimarisi`.

## "En iyi X" listelerine girmek

"En iyi [kategori]" sorgularında sıralanan ve yapay zekâ motorlarının aynı soru sorulduğunda kaynak gösterdiği liste ve karşılaştırma yazıları. Yapay zekâ kısa listeleri için kategorideki en değerli sayfalar bunlardır.

**Bul:**
- Kategorinin Türkçe kalıplarını ara: "en iyi X", "X önerileri", "X tavsiye", "X alternatifleri", "X mi Y mi", "X karşılaştırma", "X yorumları", "X güvenilir mi"; kullanım ve kitleye göre türevleriyle ("küçük işletmeler için en iyi ön muhasebe programı", "çocuklar için en iyi İngilizce uygulaması")
- Aynı soruları ChatGPT, Perplexity, Gemini ve AI Overviews'da sor ve hangi yazıların kaynak gösterildiğini kaydet
- İki veya daha fazla rakibini anıp seni anmayan listeleri işaretle

**Ele:** Güncellenen, sıralanan veya kaynak gösterilen ve ürünleri bir kanıtla değerlendiren listeleri seç. Her yeri satan bir liste reklamdır; oradaki her yerleşim `sponsored` bağlantı ve okura görünen bir reklam açıklaması gerektirir.

**İste:** Yazarın seni dürüstçe değerlendirmesi için gerekenleri ver: kısa ürün özeti, kime en uygun olduğu, fiyat, ücretsiz hesap veya demo, ekran görüntüleri. Birinci sıraya konmayı isteme. Kategori liderini başa koyup alternatiflerin nerede öne geçtiğini anlatan listeler, motorların daha çok güvendikleridir.

**Dikkat:** Listeye girmek için ödeme isteyen yazarlar. Ödeme ancak uygun bağlantı niteliği ve açık reklam etiketiyle olur; yerleşimin yalnız yönlendirme trafiği ve yapay zekâ görünürlüğü için değip değmediğine karar ver. Kendi sitende "en iyi X" listesi yayımlıyorsan ve kendi ürününü başa koyuyorsan karşılaştırmalı reklam kuralları için `pazarlama:karsilastirma-sayfalari`.

## Kaynak ve araç sayfaları

Bir alandaki araçları, rehberleri veya şablonları listeleyen derleme sayfalar: üniversite ve kütüphane kaynak sayfaları, dernek ve oda üye kaynakları, "kullandığımız araçlar" sayfaları ve GitHub'daki "awesome" listeleri.

**Bul:**
- Türkçe: `"[konu]" "faydalı bağlantılar"`, `"[konu]" "yararlı linkler"`, `"[konu]" inurl:kaynaklar`, `"[konu]" intitle:araçlar`, `"[konu]" "kaynak listesi"`
- Kurum türüne göre: `"[konu]" site:edu.tr`, `site:org.tr`, `site:bel.tr`, `site:gov.tr` (bu sitelerle çalışmanın etik sınırları için [turkiye-baglanti-kaynaklari.md](turkiye-baglanti-kaynaklari.md))
- İngilizce: `"[topic]" inurl:resources`, `"[topic]" "useful links"`, GitHub'da `awesome-[topic]`

**İste:** Listeye uyan tek varlığı göster. Ürün ana sayfaları kaynak sayfalarına nadiren uyar; ücretsiz araçlar, şablonlar ve rehberler uyar.

## Kırık bağlantı değiştirme

Başkasının sayfasında, senin varlığının yerini tutabileceği ölü bir bağlantı.

1. Alanındaki sayfalarda 404'e giden dış bağlantıları bul. Ahrefs ve Semrush bir alan adındaki kırık dış bağlantıları raporlar; Wayback Machine (https://web.archive.org) ölü sayfanın ne içerdiğini gösterir.
2. Çok sayfanın bağlantı verdiği ölü kaynakları seç. Elli sayfanın bağlantı verdiği tek bir ölü çalışma, elli aday demektir. Türkiye'de kapanan haber siteleri, güncellenmeyen kurum sayfaları ve adres değiştiren kamu verileri sık rastlanan ölü kaynaklardır.
3. Yerine önereceğin sayfanın, ölü sayfanın kapsadığını kapsadığından emin ol. Kapsamıyorsa önce üret ya da vazgeç.
4. Site sahibine hangi bağlantının nerede kırık olduğunu söyle (bir düzeltme kazanır), sonra sayfanı seçeneklerden biri olarak öner.

## Uzman katkısı ve konuk yazılar

Alıcılarının okuduğu editoryal sitelere yazmak. Amaç o kitleye erişmek ve güven kazanmak; bağlantı yan üründür.

- Yazarın gerçek uzmanlığı olan ve sitede eksik kalan konuları öner.
- Bir editörün gönderileri incelediği, editoryal standardı olan sitelere yaz. Her konuda her yazıyı kabul eden "bize yazın" veya "misafir yazar ol" sayfalarını ve konuk yazı yeri satanları atla. Türkiye'de sektör dergilerinin ve meslek kuruluşlarının yayınları, girişim medyasının yorum köşeleri ve tanınmış sektör blogları iyi adaylardır.
- Yazar kutusunda marka adı veya sade bir bağlantı ve okura yardım ettiği yerde en fazla bir metin içi bağlantı kullan. Konuk yazılarda anahtar kelime dolu çapa metni Google'ın adını verdiği bir bağlantı spam'i örneğidir.
- Uzman görüşü talepleri ve derleme katkıları aynı taktiğin hafif hâlidir; gazeteci talepleri için `pazarlama:halkla-iliskiler` (henüz yayımlanmadıysa orijinal paketteki `public-relations`).

## Devredilen taktikler

Bu taktiklerin kendi skill'leri var. Onları kullan, sonuçları burada say.

| Taktik | Skill | Bağlantı ve kaynak gösterilme açısından kattığı |
|---|---|---|
| Veriye dayalı dijital PR, gündeme bağlanma (newsjacking), gazeteci talepleri, basın bülteni | `pazarlama:halkla-iliskiler` (henüz yayımlanmadıysa orijinal paketteki `public-relations`) | Haber sitelerinden ve sektör basınından editoryal bağlantılar; en yüksek tavan ve en çok emek |
| Podcast konukluğu | `pazarlama:halkla-iliskiler` | Bölüm notu bağlantıları ve yapay zekâ motorlarının erişebildiği dökümler |
| Girişim, SaaS, yapay zekâ ve MCP rehberleri, yerel rehberler | `pazarlama:dizin-kayitlari` (henüz yayımlanmadıysa orijinal paketteki `directory-submissions`) | İlgili bağlantılardan bir temel ve keşfedilme |
| Google Yorumları, Şikayetvar, pazaryeri yorumları; global B2B için G2 ve Capterra | `pazarlama:tavsiye-programi` (henüz yayımlanmadıysa orijinal paketteki `referrals`) | Yapay zekâ motorlarının kısa listeler için kaynak gösterdiği yorum sayfaları. Gerçeğe aykırı yorum yazdırmak yasaktır; bkz. `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir) |
| Ekşi Sözlük, forumlar, Reddit, Discord, Telegram ve WhatsApp toplulukları | `pazarlama:topluluk-pazarlama` (henüz yayımlanmadıysa orijinal paketteki `community-marketing`) | Motorların eriştiği başlıklarda anılmalar. Kendi kimliğinle katıl ve bağını açıkla; yerleştirilmiş yazılar ve sahte hesaplar platform kurallarını bozar ve silinir |
| Ortak içerik ve iş ortağı kampanyaları | `pazarlama:ortak-pazarlama` (henüz yayımlanmadıysa orijinal paketteki `co-marketing`) | İş ortaklarının kitlesinden bağlantılar, ilgili karşılıklı bağlantılarla |
