# Site Yayına Alma Kontrolü

Bir site yayına girmeden önce ve hemen sonra yapılacak kontroller: yeni site, yeniden tasarım, altyapı taşıması (ör. bir e-ticaret altyapısından diğerine) veya büyük yeni bir bölüm. Ürün lansmanları, altlarındaki site bozulduğunda sessizce başarısız olur; bu hataların çoğu ana sayfadan görünmez.

Üç turda çalıştır: geçişten önce, geçiş anında ve sonraki iki haftada.

## Geçişten önce

**İçerik ve bağlantılar**
- [ ] Plandaki her sayfa var ve son metniyle duruyor ("lorem ipsum", "sonra yazılacak" veya deneme fiyatı yok)
- [ ] Hazırlık (staging) sitesini kırık iç bağlantılar ve eksik görseller için tara
- [ ] Yasal sayfalar mevcut ve güncel: KVKK aydınlatma metni, çerez politikası ve çerez onay bandı, kullanım koşulları; satış yapılıyorsa mesafeli satış sözleşmesi, ön bilgilendirme formu, iade ve cayma koşulları; abonelik varsa iptal yolu. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, `references/tuketici-ve-abonelik.md` (hukuki tavsiye değildir)
- [ ] İletişim bilgileri, fiyatlar (KDV dâhil gösterim: `references/indirim-ve-fiyat.md`) ve plan adları satış ve destek ekibinin söyledikleriyle aynı

**Formlar ve dönüşümler**
- [ ] Her formu deneme kaydıyla gönder; gelen kutusuna, CRM'e veya gitmesi gereken araca ulaştığını doğrula
- [ ] Onay mesajları ve yönlendirmeler çalışıyor; spam koruması gerçek gönderimleri engellemiyor
- [ ] Formlarda aydınlatma metni bağlantısı var; ticari ileti onayı ayrı ve önceden işaretlenmemiş kutuyla alınıyor ve İYS'ye aktarılıyor (`references/iys-ticari-ileti.md`)
- [ ] Dönüşüm takibi düğme tıklamasında değil, onaylanmış gönderimde tetikleniyor (kurulum ve test: `pazarlama:donusum-takibi`)
- [ ] Analitik her sayfada bir kez kurulu, iç trafik filtreli (`pazarlama:analitik`)
- [ ] Çerez onay bandı çalışıyor ve etiketler verilen onaya uyuyor

**SEO**
- [ ] Her sayfanın benzersiz bir title'ı, meta description'ı ve tek bir H1'i var
- [ ] Canonical etiketleri hazırlık sitesini değil, canlı alan adını gösteriyor
- [ ] Hazırlık sitesi `noindex` veya parola korumalı, canlı site **değil** (lansman günü en sık yapılan SEO hatası, hazırlık sitesindeki `noindex`'i canlıya taşımaktır)
- [ ] `robots.txt` dizine eklenmesini istediğin sayfalara izin veriyor; XML site haritası canlı URL'leri listeliyor
- [ ] Yapısal veri doğrulanıyor (Google özellikleri için Rich Results Test, geri kalanı için Schema Markup Validator; `pazarlama:yapisal-veri`)
- [ ] Türkçe URL'ler (slug) kurallara uygun: `pazarlama:seo-denetimi` → `references/turkce-seo.md`
- [ ] Taşımada: yönlendirme haritası yüklü ve eski URL'lerden bir örneklemle test edildi (`pazarlama:site-mimarisi` → `references/altyapi-ve-tasima.md`)

**Performans ve erişim**
- [ ] Ana şablonlarda Core Web Vitals mobilde kabul edilebilir
- [ ] Sayfalar mobilde, Safari'de ve uygulama içi tarayıcılarda (Instagram, Facebook, LinkedIn) çalışıyor; WhatsApp'ta paylaşılan bağlantının önizlemesi doğru
- [ ] Görsellerin alt metni, formların etiketleri var; klavyeyle gezinme çalışıyor
- [ ] URL paylaşıldığında Open Graph görselleri ve başlıkları doğru görünüyor

**Geri alma**
- [ ] Bu platformda nasıl geri alınacağını biliyorsun ve birisi bunu bir kez denedi. Örnekler (orijinal pakete göre): Vercel ve Netlify önceki bir dağıtımı (deployment) yeniden öne alır; Webflow site yedeğini geri yükler; WordPress yedekleme eklentisinden veya barındırma firmasının anlık görüntüsünden geri yükler; Ploy ◆ Deploys ekranından önceki bir dağıtımı öne alır (CLI'ı her zaman canlıya yayımlar, hazırlık hedefi yoktur; bu yüzden yayımlamadan önce önizle). Hazır e-ticaret altyapılarında (ikas, Ticimax, IdeaSoft, T-Soft gibi) tema ve içerik geri alma imkânını altyapının destek ekibine sor.
- [ ] Geçiş DNS değişikliği içeriyorsa DNS TTL değeri bir gün önceden düşürüldü

◆ işareti bu skill'in uyarlandığı orijinal deponun bir [Doğrulanmış İş Ortağını (Verified Partner)](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md#verified-partners) (İngilizce) gösterir: bir açıklamadır, tavsiye değildir.

## Geçiş anında

- [ ] Yönlendirmeleri yeni siteyle aynı anda canlıya al
- [ ] HTTPS her ana makine adında (`www` ve çıplak alan adı) çalışıyor ve biri diğerine yönleniyor
- [ ] Trafiği en yüksek 10 sayfayı aç; içeriği, title'ı, canonical'ı ve 200 durum kodunu kontrol et
- [ ] Gerçek bir form gönder ve gitmesi gereken her yere ulaştığını doğrula
- [ ] Site haritasını Search Console'a ve Bing Webmaster Tools'a gönder; analitikte Yandex trafiği anlamlıysa Yandex Webmaster'a da (`pazarlama:seo-denetimi`)
- [ ] Canlı sitenin `noindex` olmadığını yeniden kontrol et
- [ ] Ödeme akışını (iyzico, PayTR gibi sanal POS veya uygulama içi satın alma) küçük tutarlı gerçek bir işlemle dene ve iadesini yap

## İlk iki hafta

- [ ] Search Console: ilk hafta her gün, sonra haftada bir kapsamı ve 404'leri izle; eksik yönlendirmeleri ortaya çıktıkça düzelt
- [ ] Trafiği ve dönüşümleri önceki aynı dönemle yalnız toplamda değil, sayfa sayfa karşılaştır
- [ ] Dönüşümlerin her reklam platformuna beklenen oranda ulaştığını doğrula
- [ ] Hâlâ yönlendirilmiş URL'leri gösteren iç bağlantıları düzelt
- [ ] Ekibin ve müşterilerin bildirdiği hataları topla, hangisinin acil olduğuna karar ver
