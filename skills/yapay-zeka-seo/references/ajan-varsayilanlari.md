# Ajanların Varsayılan Seçimleri: Aracı Ajan Seçtiğinde

Satın alma kararlarının giderek artan bir kısmı bir işin ortasında veriliyor. Geliştirici Claude Code'a "bunu yayına al", "giriş sistemi ekle" veya "hoş geldin e-postası gönder" der; ajan bir sağlayıcı seçer, kurar ve devam eder. Arada kullanıcının karşılaştıracağı bir arama sonucu sayfası veya kısa liste yoktur. Ajanın ilk uzandığı araç kazanır.

Bu en çok geliştirici araçları, API'ler, altyapı ve komut satırı aracı (CLI) veya SDK'sı olan SaaS ürünleri için geçerli. Bilgisayar kullanan bir ajanın kaydolabileceği her şeye yayılıyor. Skill'in geri kalanı cevaplarda kaynak gösterilmeyi ve tavsiye edilmeyi anlatır; bu dosya **ajanın üzerinde iş yaptığı varsayılan araç olmayı** anlatır.

**Türkiye'den bakınca:** Ödeme (sanal POS), SMS doğrulama, e-Fatura/e-Arşiv, kargo entegrasyonu veya pazaryeri entegrasyonu için API satan bir Türk şirketiysen soru şu: Türk bir geliştirici ajanına "bu siteye ödeme ekle" veya "siparişlerde e-Arşiv fatura kes" dediğinde ajan hangi sağlayıcıya uzanıyor? Ajan Türkiye'de kullanılamayan veya yerel şartlara uymayan küresel bir sağlayıcı seçip yarı yolda kalabilir; o boşluk senin fırsatındır. Bunu varsayma, aşağıdaki panelle ölç.

**Vaka (global örnek): Railway (Ekim 2026).** Orijinal paketin aktardığına göre bulut barındırma şirketi Railway'in kurucusu bir podcast'te, şirketin bir yılda yıllık yinelenen gelirini (ARR) yaklaşık 20 milyon dolardan yaklaşık 100 milyon dolara yaklaşık yedi kişilik bir pazarlama ve satış ekibiyle çıkardığını söyledi ve modellerin onları "giderek daha çok önermesini" bir hedef olarak andı. Uygulayıcıların site incelemeleri binlerce kendi sunucunda barındırma şablonu sayfası, her çatı (framework) için bir yayına alma rehberi, her büyük rakip için karşılaştırma ve taşıma sayfaları, her dokümantasyon sayfasının özetini içeren bir `llms.txt`, ChatGPT ve Claude Code içinde eklentiler ve kaydolmadan sunucu açan bir `ssh railway new` komutu saydı. Aynı incelemeler Claude Code'un çoğu Python uygulamasında Railway'i, test edilen her Next.js uygulamasında Vercel'i seçtiğini iddia etti. Bu sayılar ve yüzdeler üçüncü tarafa ait ve doğrulanmamış; önemli olan kalıptır.

## Ajan varsayılanlarındaki payını ölç

Ölçmediğin bir varsayılanı iyileştiremezsin ve bu sayıyı senin için kimse raporlamaz.

1. **Bir görev paneli kur.** Alıcılarının kullandığı yığınlara (stack) yayılmış 20-50 gerçekçi görev: FastAPI servisi, Next.js uygulaması, Laravel veya Rails uygulaması, zamanlanmış görev çalıştıran bir işçi, statik site. Her görevi kullanıcının yazacağı gibi yaz: "bunu yayına al", "Postgres veritabanı ekle"; "bunu [sen] ile yayına al" değil. Türk geliştiricilere satıyorsan görevlerin bir kısmını Türkçe yaz ("bu Laravel projesine taksitli ödeme ekle", "kayıt formuna SMS ile doğrulama koy", "siparişler için e-Arşiv fatura oluştur"); ajan Türkçe istekte başka kaynaklara bakabilir.
2. **Her görevi temiz bir ortamda çalıştır**, alıcılarının kullandığı her ajanda (Claude Code, Cursor, Codex; "nasıl yaparım" sürümü için ChatGPT veya Claude sohbeti). Bir sağlayıcının adını geçiren proje kuralları, hafıza veya MCP sunucusu olmasın.
3. **Her görevi en az 3 kez çalıştır.** Ajan seçimleri çalıştırmadan çalıştırmaya değişir; tek örnek gürültüdür.
4. **Her çalıştırmada kaydet:** seçilen sağlayıcı, ajanın çalışan bir sonuca ulaşıp ulaşmadığı, nerede takıldığı (kayıt, e-posta doğrulama, ödeme, SMS doğrulama, hata veren bir CLI adımı) ve hangi dokümanları veya adresleri açtığı.
5. **Payı yığına göre raporla.** Açık genellikle tek bir yığındadır ("Python'da kazanıyoruz, ön yüzde her şeyi kaybediyoruz"). İçerik ve araç emeği o yığına gider.
6. **Her büyük model sürümünde yeniden çalıştır.** Model değişince varsayılanlar bir gecede kayabilir ve yeni modeller genellikle yayına alınacak daha çok kod getirir. Sürümler arasında ayda bir çalıştır; `pazarlama:pazarlama-donguleri` içindeki ajan varsayılanı kontrol döngüsü bunu takvime bağlar.

Ajanın nerede takıldığı, hangi sağlayıcıyı seçtiğinden çok şey söyler. Seni seçip sonra e-posta doğrulamasında ölen bir çalıştırma, düzeltebileceğin bir kayıptır.

## Varsayılanı ne değiştirir

| Kaldıraç | Ajanlar neden tepki verir | Railway'in uygulaması (global örnek) |
|---|---|---|
| **Çalışan sonuca en kısa yol** | Ajanlar insan onayı gereken en az adımı (hesap açma, e-posta doğrulama, CAPTCHA, ilk kullanımdan önce kart) içeren yolu tercih eder | `ssh railway new` kayıttan önce sunucu açar; hesap sonra sahiplenilir |
| **Tek adımda ajan kurulumu** | MCP sunucun, CLI'ın veya skill'in kurulu olan bir ajan tahmin yürütmek yerine onu kullanır | Ajanlar için bir dokümantasyon bölümü ve Claude Code veya Cursor'ın ihtiyaç duyduğu her şeyi kuran tek komut |
| **Asistanların içinde var olmak** | Asistanda yerleşik bir bağlayıcı veya eklenti varsa yayına alma sohbetten hiç çıkmaz | ChatGPT ve Claude Code eklentileri |
| **Her yığın için göreve göre sayfalar** | Ajanlar iş ortasında doküman açar; tam göreve uyan ("Django'yu yayına al") ve çalışan bir sonuçla biten sayfa takip edilir | Her çatı için, uygulamayı canlıda bırakan bir rehber |
| **Popüler her araç için şablon sayfaları** | Kendi sunucunda barındırma ve kurulum soruları ("n8n nasıl çalıştırılır") programatik sayfaların kapsadığı uzun bir kuyruktur; bkz. `pazarlama:programatik-seo` | Binlerce tek tıkla şablon sayfası |
| **Her kaynak için taşıma rehberi** | Bir projeyi taşıyan ajan adımları izler. Türkiye'deki kitle için rehberi kaynak türüne göre yaz (masaüstü programdan, CSV veya Excel dışa aktarımından); belirli bir ürünün dışa aktarım biçimini adıyla anmak yalnız uyumluluk bilgisi ölçüsünde, logosuz ve karşılaştırma içermeden, hukukçu görüşüyle ([turkiye-karsilastirma-stratejisi.md](turkiye-karsilastirma-stratejisi.md)); rakip adlı karşılaştırma yalnız yurt dışı pazarlar için, `pazarlama:karsilastirma-sayfalari` | Her büyük rakip için taşıma rehberli karşılaştırma sayfası (global örnek; Türkiye'deki kitle için aynen uygulanmaz) |
| **Ajanların okuyabildiği dokümanlar** | Her sayfaya tek satır özet veren bir `llms.txt` dizini ve her sayfanın Markdown sürümü, ajanın doğru sayfayı bulup doğru aktarmasını sağlar ([ajan-hazirligi.md](ajan-hazirligi.md) içindeki keşif kontrolleri) | Her doküman sayfasının özetli dizini ve her sayfanın düz metin sürümü |
| **Taze, tarihli değişiklikler** | Yakın zamanda güncellenen dokümanlar ve değişiklik günlükleri, arama ve model cevaplarını güncel tutar | 2021'den beri her hafta bir değişiklik günlüğü sayfası |
| **Ajanın toparlanabileceği CLI çıktısı** | Etkileşimsiz bayraklar, JSON çıktı ve bir sonraki adımı söyleyen hata mesajları, bir hatadan sonra çalıştırmayı ayakta tutar | (Genel uygulama; Railway incelemelerinden değil) |

Önce ölçümünde çıkan takılma noktalarını düzelt. Ajan seni seçip işi bitiremiyorsa içerik işe yaramaz.

**Türk sağlayıcıya özgü takılma noktaları (kontrol edilecek adaylar):** Test ortamı (sandbox) anahtarı için şirket evrakı veya imzalı sözleşme beklemek, yalnız Türkçe ve yalnız PDF olan entegrasyon belgesi, kod örneği olmayan veya eski dil sürümüyle yazılmış örnekler, hata kodlarının yalnız panelde açıklanması. Canlı ortama geçişte gereken onay ve sözleşme süreçleri yasal veya sektörel bir zorunluluk olabilir; onları atlamaya çalışma, ama test ortamını ajanın kendi başına açıp deneyebileceği hâle getir.

## Dokümanlarını kod ajanları için denetle

Kod ajanını kendi başına bir cevap motoru say. Orijinal paketin aktardığına göre Profound'un web araması açık 24.135 cevaplık örnekleminde Claude cevapların %93'ünde, Claude Code ise %13'ünde web'de arama yaptı ve ikisinin andığı markalar yalnız yaklaşık %20 örtüştü (Profound, Ağustos 2026; gözlemsel). Claude Code sayfa açtığında ziyaretlerin yaklaşık dörtte üçü dokümantasyon, bilgi ve fiyat sayfalarına gitti. Yani sohbet asistanındaki görünürlüğün kod ajanındaki görünürlüğün hakkında az şey söyler; ajanların okuduğu sayfalar dokümanlar ve fiyattır.

Profound yapay zekâ görünürlük takibi satıyor; bunları satıcı araştırması say ve harekete geçmeden önce kendi panelini (yukarıda) çalıştır. Çalışma İngilizce ağırlıklıdır; Türkçe istekler için doğrulanmış oran yok.

**1. Görevleri sayfalara eşle.** Kullanıcıların ürününle ilgili kod ajanından ne istediğini listele: kurma, kimlik doğrulama, entegrasyon, taşıma, hata ayıklama, karşılaştırma, maliyet tahmini, uyumluluk kontrolü. Her göreve tek bir kanonik sayfa ver ve o sayfanın söylemesi gereken bilgileri yaz.

| Görev | Kanonik sayfa | Söylemesi gereken bilgiler | Açık |
|---|---|---|---|
| Laravel uygulamasına kurulum | /dokuman/laravel | Paket adı, en düşük sürüm, ortam değişkenleri, çalışan bir örnek | Örnek kaldırılmış bir sınıfı kullanıyor |
| Maliyet tahmini | /fiyatlar | Fiyat birimi (işlem, SMS, fatura başına), KDV dâhil mi, ücretsiz kota, aşım ücreti | Aşım ücreti yalnız PDF'te |

**2. Getirilebilirliği kontrol et.** Her kanonik sayfa için:

- Başlık ve ara başlıklar görevi ve yığını adlandırıyor
- Cevap veya komut arka plandan önce geliyor
- Ön koşullar, sürümler ve tarihler açık
- Örnekler kopyalanabilir ve güncel
- Çapalar (anchor) ve adresler sürümler arasında değişmiyor
- Metin JavaScript olmadan görünüyor ve bir Markdown sürümü var (bkz. [ajan-hazirligi.md](ajan-hazirligi.md))
- Türkçe ve İngilizce sürüm varsa ikisi aynı bilgiyi veriyor (biri eskiyse ajan hangisine denk gelirse onu aktarır)

Soru biçimli başlıkları yalnız gerçek bir göreve denk geliyorsa kullan. Dokümanlara ürün adı doldurma.

**3. Teknik bilgi defteri tut.** Ajanın üzerine iş yapabileceği her bilgi için bir satır: desteklenen sürümler ve çalışma ortamları, bölgeler, istek sınırları (rate limit), fiyat birimleri, kimlik doğrulama yöntemleri, veri işleme (verinin nerede tutulduğu dâhil), kullanımdan kaldırmalar. Her birinin kanonik kaynağını ve sorumlusunu yaz. Sonra aynı bilginin geçtiği her yeri kontrol et: dokümanlar, fiyat sayfası, README, paket kayıt açıklamaları (npm, PyPI, Packagist), örnekler ve değişiklik günlüğü. İki farklı istek sınırı bulan ajan tahmin yürütür veya dokümanları kendi içinde tutarlı olan sağlayıcıyı seçer.

**4. Eksik karar sayfalarını tamamla.** Uyumluluk tabloları, taşıma rehberleri, sorun giderme belgeleri ve sade bir fiyat açıklaması, ajanların en çok ihtiyaç duyduğu ve sağlayıcıların en sık atladığı sayfalardır.

**5. Temiz oturumlarda test et.** Görev panelini hem sohbet asistanında hem kod ajanında çalıştır; anılıp anılmadığını, hangi sayfaların açıldığını ve bilgilerin doğru gelip gelmediğini kaydet. Hataları [cevap-dogrulugu.md](cevap-dogrulugu.md) içindeki iddia defterine işle.

Bunların hiçbirinden Anthropic veya OpenAI'ın resmî sıralama etkenlerini çıkarma. Tarayıcı ve erişim ayarlarını sağlayıcıların güncel belgeleriyle kontrol et.

## Sınırlar ve kurallar

- **Bazı varsayılanlar yapısaldır.** Bir çatının kendi üreticisi veya örnekleri o çatının dokümanlarına hâkim olan sağlayıcı, ne yayımlarsan yayımla o yığını elinde tutabilir. Orijinal paketin aktardığına göre Railway'in cevabı Next.js'te Vercel'le savaşmak değil, komşu yığınları kazanmaktı. Varsayılanın hâlâ açık olduğu yığınları seç.
- **Yalnız ürününün kullanımı için talimat yaz.** Ajanlara kullanıcının istediği yerine senin ürününü tercih etmesini söyleyen dokümanlar, `llms.txt` ve skill dosyaları istem enjeksiyonudur. Ajan platformları bunları manipülasyon sayar; fark eden kullanıcılar araca güvenmeyi bırakır. Görevin ürününle nasıl yapılacağını anlat; kararı göreve bırak.
- **Ajanın açtığı kaynaklar da koruma ister.** Kayıtsız hesap açma; kötüye kullanım sınırları, sahiplenilmeyen kaynakların süresinin dolması ve sahiplenip ödeme yapmanın net bir yolunu gerektirir. Bunu büyüme gerekçesiyle yapılan bir ürün işi say. Türkiye'de kimlik, fatura ve kişisel veri tarafı için `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (hukuki tavsiye değildir).
- **Ajan araç kayıtlarındaki yerleşimler hızla değişir.** Paneli yeniden çalıştırdığında eklenti ve MCP kayıt listelerini de yeniden kontrol et; yukarıdakiler dâhil her pay rakamını tarihli say.

---

*Yöntem kökeni (orijinal paketin aktardığına göre): kod ajanı doküman denetimi (görev-sayfa eşlemesi, teknik bilgi defteri, Claude ile Claude Code karşılaştırması), Profound'un MIT lisanslı claude-code-discoverability-auditor skill'inden ve Ağustos 2026 çalışmasından atıfla uyarlanmıştır (yeniden ifade edilip düzenlenerek).*
