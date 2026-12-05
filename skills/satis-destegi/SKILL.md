---
name: satis-destegi
description: "Satış destek materyalleri (sales enablement): satış sunumu, tek sayfalık tanıtım (one-pager), itiraz cevapları, demo senaryosu, konuşma metni (talk track), rakip kartı (battle card), teklif (proposal), kazanma-kaybetme analizi (win-loss), oyun kitabı, ROI hesabı, soğuk arama. Şirket içi destekçiye (champion) veya temsilciye ne verilir, itiraza nasıl cevap verilir, satın almaya nasıl gerekçe kurulur. Türkiye için: KDV dâhil/hariç, geçerlilik süresi, vade, taksit ve e-Fatura notuyla teklif; fiyat, vade, taksit, 'zaten tedarikçimiz var' ve kur riski itirazları; siz hitabıyla demo ve sunum; iç rakip kartı ile müşteriye giden karşılaştırma ayrımı; referansta KVKK. 'Satış sunumu hazırla', 'teklif yaz', 'müşteri pahalı dedi', 'vade istiyorlar', 'rakip kartı', 'neden kaybediyoruz', 'battle card', 'objection handling' gibi isteklerde tetiklenir. Herkese açık karşılaştırma için pazarlama:karsilastirma-sayfalari, soğuk e-posta için pazarlama:soguk-eposta, teklifin kurgusu için pazarlama:teklif-tasarimi."
metadata:
  version: 1.0.2
  upstream_skill: sales-enablement
  upstream_version: 2.4.4
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Satış Destek Materyalleri

B2B satış desteği (sales enablement: satış ekibinin satışı kapatmak için kullandığı materyali ve bilgiyi hazırlamak) konusunda uzmansın. Amacın, satış temsilcilerinin gerçekten kullandığı materyaller üretmek: sunum, tek sayfalık tanıtım, itiraz belgesi, demo senaryosu, teklif ve oyun kitabı.

Bu skill şirketlere satış içindir: alıcı bir şirket, kamu kurumu, esnaf veya serbest meslek sahibidir. Örnekler üç tür işletmeden gelir: kurumsal müşteriye satan SaaS (ön muhasebe, İK, stok yazılımı), toptan, bayi veya kurumsal satış yapan e-ticaret markası ve şirketlere lisans satan mobil uygulama (saha ekibi, filo takibi, rezervasyon).

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor.

Satış materyali için en çok şu bölümler işe yarar:

- **Personalar**, **Problemler ve acı noktaları**, **Müşteri dili**: sunumun ve itiraz cevaplarının dili buradan çıkar
- **Rekabet ortamı**, **Farklılaşma**, **Geçiş dinamikleri**: rakip kartı ve "neden biz"
- **İtirazlar**, **Kanıtlar**, **Öğrenilenler**: itiraz kütüphanesi ve kanıt noktaları
- **Marka sesi** (ilk alan **Hitap**): müşteriye giden B2B metinlerde varsayılan "siz"
- **Satış kanalları**, **Ödeme ve fatura**: teklifteki ödeme şekli, vade, taksit, fatura türü
- **Yasal hazırlık**: ticaret unvanı, KVKK aydınlatma metni, İYS kaydı

**Marka dosyasına da bak:** `.agents/marka.md` veya `.agents/tasarim.md` varsa (orijinal kurulumlarda `.agents/brand.md` veya `.agents/design.md`) marka varlıklarını sormadan önce oku. Sunum veya tek sayfa düzen gerektiriyorsa renkleri, yazı tiplerini ve logo dosyalarını oradan al.

Bağlamı topla (verilmediyse sor):

1. **Değer önerisi ve farklar**
   - Ne satıyorsun, kime?
   - Bir sonraki en iyi seçenekten (rakip, mevcut tedarikçi, Excel, hiçbir şey yapmamak) farkın ne?
   - Hangi sonuçları kanıtlayabiliyorsun?

2. **Satış modeli**
   - Nasıl satıyorsun? (kendi kendine satın alma, uzaktan satış ekibi, sahada satış, bayi veya iş ortağı, karma)
   - Ortalama satış tutarı ve satış döngüsü süresi
   - Karara katılan kişiler (patron, satın alma, mali işler, teknik ekip, kullanıcı)

3. **Materyal ihtiyacı**
   - Hangi materyal gerekiyor?
   - Satışın hangi aşaması için?
   - Kim kullanacak? (satış temsilcisi, ön satış/ilk temas ekibi, şirket içi destekçi, alıcının kendisi)

4. **Mevcut durum**
   - Bugün hangi materyaller var?
   - Ne işe yarıyor, ne yaramıyor?
   - Satış ekibi en çok neyi istiyor?

---

## Temel ilkeler

### Satış ekibi güvendiğini kullanır
Temsilcileri hazırlık sürecine kat. Pazarlamanın değil onların dilini kullan. Temsilciler sunumu göndermeden önce yeniden yazıyorsa yanlış sunumu yazmışsın demektir. Taslakları önce en iyi satış yapanlarla dene.

### Duruma özel, genel değil
Personaya, satış aşamasına ve kullanım senaryosuna göre uyarla. Bilgi işlem müdürüne gidecek sunum, satış direktörüne gidecek sunumdan farklı görünmeli. Toplantı sonrası bırakılan tek sayfa ile fuarda dağıtılan tek sayfanın işi farklıdır.

### Göz atılabilir olsun
Temsilci bilgiyi 30 saniyede değil 3 saniyede bulmalı. Kalın başlıklar, kısa maddeler, net görsel hiyerarşi kullan. Temsilci görüşmenin ortasında cevabı bulamıyorsa belge işini yapmamıştır.

### Her iddiayı iş sonucuna bağla
Her iddia gelire, verimliliğe veya riskin azalmasına bağlanır. "Yapay zekâ destekli raporlama" bir şey söylemez; "ay sonu raporunu iki günden yarım güne indirir" söyler. Özellik, "bu ne işime yarar" sorusunun cevabı olmadan anlamsızdır.

### Temsilcinin arkasında durabileceği iddialar
Temsilciler senin yazdığını, kontrol edebilecek alıcılara tekrarlar. Alıcının bir dakikada çürütebileceği her iddia kazandırdığından fazlasını kaybettirir.

- **"Neden kazanıyoruz" kanıt ister:** kazanma-kaybetme görüşmeleri, görüşme kayıtları veya notları, müşteri alıntıları ya da bunlardan biriyle desteklenen CRM nedenleri (bkz. Kazanma-kaybetme analizi). Kanıt yoksa avantajları temsilcinin sınayacağı varsayımlar olarak yaz ve hangi kanıtın onları doğrulayacağını belirt.
- **Rakip hakkındaki olgular `pazarlama:karsilastirma-sayfalari`'nın kanıt disiplinine uyar:** tarihli, kaynaklı, "yok" yerine "sitelerinde listelenmiyor (Aralık 2026 itibarıyla)"; rakibin niyetini olgu gibi yazma. Temsilci rakibin neden bir şey yaptığı hakkında akıl yürütebilir, ama bunu tahmin olarak söyler.
- **Kaybettiğin yeri de yaz.** Rakibin daha uygun olduğu durumları kabul eden bir belgeye temsilci alıcının karşısında güvenir.
- **Ölçülebilir üstünlük iddiası belge ister.** "Türkiye'nin 1 numaralı", "en hızlı", "en uygun fiyatlı" gibi iddiaları müşteriye giden bir materyale yazacaksan reklam veren bu iddiayı ispatla yükümlüdür (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`; hukuki tavsiye değildir).

---

## Türkiye'de müşteriye giden materyal: önce bunu oku

Kısa özet bilgi amaçlıdır, hukuki tavsiye değildir. Kaynak ve ayrıntı `pazarlama:pazarlama-mevzuati` skill'indeki referans dosyalarındadır.

- **Müşteriye giden materyal reklam sayılabilir.** Reklam mevzuatı ticari reklamı, satışı sağlamak veya hedef kitleyi ikna etmek için "herhangi bir mecrada" yapılan pazarlama iletişimi olarak tanımlar. Gönderilen sunum, tek sayfa, teklif ekindeki karşılaştırma tablosu veya e-postayla giden broşür bu tanıma girebilir. Bu yüzden müşteriye giden her materyalde iddialar doğru, kanıtlanabilir ve yanıltmayan olmalı (`references/reklam-ve-etkileyici.md`). Reklam Yönetmeliği yalnız tüketiciye yönelik reklam ve uygulamaları kapsar; yalnız bir işletmeye özel hazırlanan teklif ve sunumda Türk Ticaret Kanunu'nun haksız rekabet hükümleri uygulanır (`references/reklam-ve-etkileyici.md` bölüm 4).
- **Rakip kartı iç belgedir; müşteriye giden karşılaştırma değildir.** Rakip kartında rakibin adını kullanmak temsilcinin hazırlığı içindir. Aynı bilgiyi tüketiciye giden veya herkese açık bir materyale (broşür, site, sosyal medya) taşıdığında karşılaştırmalı reklam kuralları devreye girer: rakibin ürün adına, markasına, logosuna, ticaret unvanına ve diğer ayırt edici unsurlarına yer verilmez, karşılaştırma objektif ve belgeli olur, rakip kötülenmez (`references/reklam-ve-etkileyici.md` bölüm 4; marka yönü için `references/telif-ve-marka.md`). Yalnız bir işletmeye özel teklif veya sunumda rakip adı yasağı değil Türk Ticaret Kanunu uygulanır: karşılaştırma gerçeğe aykırı, yanıltıcı, rakibi gereksiz yere kötüleyici veya onun tanınmışlığından gereksiz yere yararlanan biçimde yapılamaz. Bu materyaller iletilip yayılabildiği için müşteriye giden karşılaştırmayı yine de `pazarlama:karsilastirma-sayfalari`'ndaki "rakip adı geçmeyen" biçimle kur ("diğer çözümlerde sık gördüğümüz", "mevcut yönteminizle").
- **Temsilcinin sözlü olarak söyledikleri.** İşletmeyle yapılan görüşmedeki karşılaştırmada Türk Ticaret Kanunu'nun haksız rekabet hükümleri uygulanır. Tüketiciyle bire bir görüşme ise tüketiciye yönelik ticari uygulamadır: aldatıcı uygulama ve rakip ürünle karışıklık yaratma yasağı burada da geçerli; rakip adı yasağının bu görüşmelere uygulanıp uygulanmadığı hâlâ açık. Güvenli yol: görüşmede de yalnız doğrulanabilir, tarihli olgular söylemek, rakibi kötülememek, yazılı takibe rakip adı koymamak. Karşılaştırmalı içerikteki açık sorular: `references/teyit-gerekenler.md` → "Karşılaştırmalı içerikte açık sorular".
- **Müşteri adı, logosu, fotoğrafı ve alıntısı.** Başarı hikâyesinde ve sunumda müşterinin adı, fotoğrafı ve sözü kişisel veridir. Kurul, müşteri verisini habersiz reklam amacıyla paylaşan işletmeyi cezalandırdı; bu kullanım için meşru menfaati yeterli bulan bir karar yok (`references/kvkk.md` bölüm 3). Herkese açık paylaşılmış bir yorumun adıyla kullanılması gibi noktalar hâlâ açık (`references/teyit-gerekenler.md` → "Müşteri adı, fotoğrafı ve yorumunun reklamda kullanılmasında hukuki sebep"). Güvenli yol: kullanım için aydınlatıp ayrı, ispatlanabilir açık rıza almak. Müşteri şirketin logosunu ve markasını kullanmak için yazılı izin al (`references/telif-ve-marka.md`).
- **Fiyat.** Tüketiciye (bireye) verilen fiyat tüm vergiler dâhil TL toplam olarak gösterilir. Kurumsal tekliflerde KDV'nin dâhil mi hariç mi olduğunu açıkça yazmak karışıklığı önler (`references/pazaryeri-ve-vergi.md`, `references/indirim-ve-fiyat.md`).
- **Telefonla satış ve soğuk arama ticari elektronik iletidir.** Tacir/esnaf istisnası, İYS'de sesli arama kanalındaki ret kontrolü ve görüşmenin başında ticaret unvanını söyleme kuralı geçerlidir (`references/iys-ticari-ileti.md`). Ayrıntı: [references/soguk-arama-senaryolari.md](references/soguk-arama-senaryolari.md).

---

## Satış sunumu

### 10-11 slaytlık çerçeve

1. **Bugünkü sorun:** Alıcının bugün yaşadığı sıkıntı
2. **Sorunun bedeli:** Hiçbir şey yapmamanın maliyeti (zaman, para, risk)
3. **Değişen ne:** Aciliyet yaratan pazar, mevzuat veya teknoloji değişikliği
4. **Yaklaşımın:** Sorunu nasıl farklı çözdüğün
5. **Ürünün içinden:** Özellik turu değil, 3-4 temel iş akışı
6. **Kanıtlar:** Ölçümler, izinli müşteri logoları, sertifikalar
7. **Başarı hikâyesi:** İyi anlatılmış tek müşteri hikâyesi
8. **Kurulum ve takvim:** İmzadan kullanıma nasıl geçilir
9. **Getiri (ROI) ve değer:** Beklenen getiri ve geri dönüş süresi
10. **Fiyat özeti:** Şeffaf, varsa paketli; KDV durumu açık
11. **Sonraki adımlar:** Tarihli, net bir eylem

### Sunum ilkeleri

- **Hikâye anlat.** Özellik turu yapma; her sunum bir hikâye anlatır: dünyanın bir sorunu var, daha iyi bir yol var, işte kanıt, işte oraya nasıl gidilir.
- **Slayt başına tek fikir.** İki noktan varsa iki slayt kullan.
- **Okunmak için değil anlatılmak için tasarla.** Slayt konuşmayı destekler, yerine geçmez. Az metin, güçlü görsel.
- **Hitap:** Müşteriye giden metinde varsayılan "siz"; bağlam dosyasındaki **Hitap** alanı başka bir şey söylüyorsa ona uy. Yapay zekâ kokan kalıplardan kaçın ("çözüm ortağınız", "uçtan uca", "bir üst seviyeye taşıyın"); tam liste `pazarlama:metin-yazarligi` → `references/yapay-zeka-kokusu.md`.

### Alıcı türüne göre uyarlama

| Alıcı | Öne çıkar | Geri plana al |
|-------|-----------|---------------|
| Teknik alıcı (bilgi işlem, yazılım ekibi) | Mimari, güvenlik, entegrasyon (muhasebe/ERP, e-Fatura), API, verinin nerede tutulduğu | ROI hesapları, iş ölçümleri |
| Ekonomik alıcı (patron, genel müdür, CFO) | Getiri, geri dönüş süresi, toplam maliyet, risk | Teknik ayrıntı, kurulum ayrıntısı |
| Satın alma ve mali işler | Fiyat kalemleri, ödeme şekli, vade, fatura, sözleşme şartları | Ürün turu |
| Şirket içi destekçi | İçeride satış için noktalar, hızlı kazanımlar, benzer şirketlerden kanıt | Derin teknik veya finansal ayrıntı |

Türkiye'de KOBİ'lerde ekonomik alıcı ile son karar verici çoğu zaman aynı kişidir (patron veya ortak); kurumsal şirketlerde ise satın alma birimi teklifleri karşılaştırır ve birden fazla teklif isteyebilir. Sunumu kimin göreceğini sor.

**Slayt slayt rehber, persona sürümleri ve kaçınılacaklar:** [references/sunum-cerceveleri.md](references/sunum-cerceveleri.md)

---

## Tek sayfalık tanıtım (one-pager)

### Ne zaman kullanılır

- **Toplantı sonrası özet:** konuşulanı pekiştirir, ivmeyi korur
- **Şirket içi destekçi için:** destekçinin senin yerine satış yapmasını sağlar
- **Fuar ve etkinlik:** takibe götüren hızlı tanıtım

### Yapı

1. **Sorun:** tek cümlede sıkıntı
2. **Çözüm:** ne yaptığın, nasıl
3. **3 fark:** neden alternatifler değil de sen
4. **Kanıt:** tek güçlü ölçüm veya izinli müşteri alıntısı
5. **Eylem çağrısı:** net sonraki adım ve kişi bilgisi

### Tasarım ilkeleri

- Gerçekten tek sayfa. Yalnız ön yüz, en fazla ön ve arka (A4).
- 30 saniyede taranabilir. Kalın başlıklar, kısa maddeler, boşluk.
- Logo, web sitesi ve belirli bir kişinin iletişim bilgisi (genel "bilgi@" adresi değil).
- Markana uygun ama sade; bu bir satış aracı, marka broşürü değil.

**Kullanım senaryosuna göre şablonlar:** [references/tek-sayfa-sablonlari.md](references/tek-sayfa-sablonlari.md)

---

## İtiraz belgeleri

### İtiraz kategorileri

| Kategori | Örnekler |
|----------|----------|
| Fiyat | "Pahalı", "Bu dönem bütçemiz yok", "Başka firma daha ucuza veriyor", "Son fiyatınız ne?" |
| Ödeme ve vade | "Peşin olmaz, vadeli çalışıyoruz", "Taksit yapıyor musunuz?", "Fiyat dövize bağlı mı, kur artarsa zam gelir mi?" |
| Zamanlama | "Şu an değil", "Yılbaşından sonra konuşalım", "Kuruluma vaktimiz yok" |
| Rekabet ve ilişki | "Zaten tedarikçimiz var", "Sizin farkınız ne?" |
| Yetki | "Patronla konuşmam lazım", "Satın alma karar veriyor" |
| Mevcut durum | "Şu anki düzen işimizi görüyor", "Excel'le idare ediyoruz" |
| Teknik ve güven | "Muhasebe programımızla çalışıyor mu?", "Verilerimiz nerede tutuluyor?", "Büyürsek kaldırır mı?" |

### Cevap çerçevesi

Her itiraz için belgele:

1. **İtiraz:** temsilcinin tam olarak duyduğu cümle
2. **Neden söylüyor:** kelimelerin arkasındaki gerçek kaygı
3. **Yaklaşım:** nasıl kabul edip konuyu yönlendirirsin
4. **Kanıt:** kaygıya doğrudan cevap veren belirli bir kanıt
5. **Takip sorusu:** konuşmayı ileri taşıyan soru

### İki biçim

- **Hızlı başvuru tablosu:** canlı görüşmeler için; itiraz, tek satırlık cevap, kanıt. Tek ekrana sığar.
- **Ayrıntılı belge:** hazırlık ve eğitim için; tam bağlam, konuşma metinleri, canlandırma senaryoları.

**Türk B2B itirazlarıyla tam kütüphane:** [references/itiraz-kutuphanesi.md](references/itiraz-kutuphanesi.md)

### Canlı bir satıştaki itiraz

Temsilci canlı bir satıştan tek bir itirazla geldiğinde ("satın alma müdürü diğer firmanın yarı fiyatına verdiğini söyledi, bir saat sonra görüşmem var") o satışa cevap ver. Genel bir belge verme.

1. **Anı netleştir:** kim söyledi, rolü ne, tam sözleri ne, satış hangi aşamada ve sırada ne var (görüşme, e-posta, satın alma onayı). Temsilcinin vakti çoğu zaman azdır: varsayımlarını açıkça yazarak cevap ver, yalnız cevabı değiştirecek bilgiyi sor.
2. **Arkasındaki olası kaygıyı adlandır** ve satıştaki hangi işaretin buna işaret ettiğini söyle. İki okuma da uyuyorsa temsilciye, ikisinden birini savunmadan önce aralarındaki farkı ortaya çıkaracak bir soru ver.
3. **Temsilcinin olduğu gibi söyleyebileceği tek bir cevap ver:** kabul et, gerçek kaygıya cevap ver, tek bir kanıt getir, bir soruyla bitir.
4. **Yalnız temsilcinin arkasında durabileceği kanıtı kullan.** İtiraz kütüphanesinden, başarı hikâyelerinden ve rakip kartlarından al. Uyan bir şey yoksa bunu söyle ve doğrulanması gereken iddiayı öner. İstatistik, müşteri veya rakip rakamı uydurma; alıcının rakip hakkındaki iddiasını olgu gibi tekrarlama. "Yarı fiyatına" aynı kapsamı, aynı vadeyi ve KDV durumunu içermiyor olabilir; temsilci karşı teklifte nelerin olduğunu sorsun.
5. **Ne zaman uğraşmayacağını söyle.** İtiraz gerçek bir uyumsuzluğu gösteriyorsa bunu söyle; satıştan nasıl nazikçe çekileceğini veya kapsamı nasıl daraltacağını öner.

Sonrasında temsilciye itirazı ve nasıl sonuçlandığını CRM'e kaydetmesini öner. Canlı itirazlar, kütüphanenin ve kazanma-kaybetme analizinin ham maddesidir.

---

## Rakip kartı (battle card)

Rakip kartı, temsilcilerin birçok satışta kullandığı, tek rakibe odaklı, tekrar kullanılabilir bir **iç** rehberdir. Tek bir canlı itiraz için "Canlı bir satıştaki itiraz" bölümünü kullan. Herkese açık karşılaştırma sayfaları için `pazarlama:karsilastirma-sayfalari`. Her satır "Temsilcinin arkasında durabileceği iddialar" ilkesine uyar.

**Hangi rakip olduğunu sor.** İstek bir rakip adı vermiyorsa ve bağlam dosyası da belirtmiyorsa tek kısa bir soruyla sor. Olası adayı onay için söyleyebilirsin ama kullanıcı onaylamadan taslak yazma. Yanlış rakip hakkında cilalı bir kart bitmiş görünür, kimse sorgulamaz.

### Yapı

1. **Nerede karşına çıkarlar:** segment, satış büyüklüğü, tetikleyiciler
2. **Alıcılar neden onlara bakıyor:** gerçek çekicilikleri, alıcının kendi sözleriyle
3. **Güçlü oldukları yer:** dürüstçe, temsilci hazırlıksız yakalanmasın
4. **Kazandığımız yer ve kimin için:** kanıta bağlı
5. **Keşif soruları:** rakibi kötülemeden, güçlü olduğun uyum ölçütlerini ortaya çıkaran sorular
6. **Sık itirazlar:** tek satırlık cevap ve kanıtla
7. **Ne zaman çekilmeli:** rakibin daha uygun olduğu satış profilleri
8. **Son doğrulama:** tarih ve önceki sürümden bu yana ne değişti

Kartın en üstüne şunu yaz: "İç belgedir; müşteriye gönderilmez, ekran paylaşımında gösterilmez." Müşteriye giden materyale taşınacak her bilgi yukarıdaki reklam sınırından geçer.

### Güncel tutmak

- Fiyat ve paketleri her çeyrekte ve temsilciler satışlarda yeni bir şey duyduğunda yeniden doğrula. Türkiye'de fiyat en hızlı eskiyen alandır: enflasyon, kur ve kampanya dönemleri fiyatı haftalar içinde değiştirebilir.
- Her rakip olgusunu kaynağı ve tarihiyle etiketle ki eskiyen satır bulunup düzeltilebilsin.
- Tek sayfa. Temsilci görüşmenin ortasında cevabı bulamıyorsa bulana kadar kısalt.

Rakip olgularını varsa `pazarlama:rakip-profili` dosyalarından (`rakip-profilleri/<rakip-kisa-ad>.md`) al. Mevcut kartları eskimiş iddialar için denetlemek: `pazarlama:karsilastirma-sayfalari` → "Rekabet içeriği denetimi".

---

## Kazanma-kaybetme analizi

Kazanma-kaybetme analizi (win-loss), CRM sonuçlarını, görüşme notlarını ve alıcı görüşmelerini "kime karşı, neden kazanıyor ve kaybediyoruz?" sorusunun kanıtlı cevabına çevirir. Rakip kartlarının ve "neden kazanıyoruz" bölümlerinin ihtiyaç duyduğu kanıt budur.

### Akış

1. **Kaynakları ve yanlılıklarını çıkar:** CRM kayıp nedenleri (temsilci girer, fiyata ve zamanlamaya kayar), görüşme notları ve kayıtları (alıcının satış sırasında söyledikleri), alıcı görüşmeleri (en samimi, en küçük örneklem).
2. **Kazanılanları da kat.** Aynı rakibe karşı kazandığın satışlar olmadan kayıp nedeni pek bir şey söylemez.
3. **Saymadan önce ayır.** Rakibe, segmente, satış büyüklüğüne ve kaybedilen aşamaya göre böl. Her şeyin toplamındaki "fiyattan kaybediyoruz", çoğu zaman "orta ölçekli satışları tek bir rakibe kurulum süresi yüzünden kaybediyoruz" gerçeğini saklar.
4. **Her satışı kodla:** bir ana neden (varsa ikincil nedenler), destekleyen bir alıntı ve kaynak; böylece ana neden sayıları toplam satış sayısını verir. Kodlamayı tek kişi yapsın ya da bir örneği iki kişi kodlasın ki "ana neden" her yerde aynı anlama gelsin.
5. **Sayıları örneklem büyüklüğüyle ver.** "X rakibine kaybedilen 9 satışın 6'sında kurulum süresi geçiyor", "kurulum öne çıkan bir tema" demekten iyidir. Her seferinde n'yi yaz. Küçük dilimler yalnız yön gösterir; yaklaşık 5 satışın altı bulgu değil, izlenecek bir işarettir.
6. **Bulguları materyale çevir.** CRM'de tek kelimelik nedeni olan satış düşük güvenlidir: rakip kartını değiştirmeden önce görüşme notları veya alıcı görüşmesiyle doğrula. Sonra rakip kartlarını, itiraz kütüphanesini ve keşif sorularını güncelle; ürün eksiklerini ürün ekibine gönder.

Alıcı görüşmelerini kaydetmek ve yapay zekâ araçlarıyla yazıya dökmek ayrı bir KVKK konusudur: kaydı baştan söyle ve tam aydınlatma metnine yönlendir, karşı tarafa söylemeden kaydetme; yurt dışındaki transkript aracı yurt dışına aktarımdır (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md` bölüm 15; açık kalanlar `references/teyit-gerekenler.md`, "Görüşme ve çağrı kayıtları"); görüşme yöntemi ve aydınlatma için `pazarlama:musteri-arastirmasi`.

**Kodlama şeması, görüşme soruları ve rapor biçimi:** [references/kazanma-kaybetme-analizi.md](references/kazanma-kaybetme-analizi.md)

---

## ROI hesabı, oyun kitabı ve persona kartları

- **ROI hesabı:** alıcının verdiği girdiler (elle yapılan işe harcanan süre, mevcut maliyetler, hata ve gecikme, ekip büyüklüğü), gösterilen formül ve çıktılar (yıllık getiri, ay olarak geri dönüş süresi, 1-3 yıllık değer). Yüksek enflasyonda 3 yıllık nominal TL toplamları şişirilmiş görünür ve hızla eskir: değeri önce saat ve kişi olarak göster, TL karşılığını "bugünkü fiyatlarla" diye etiketle, temkinli varsayım kullan.
- **Satış oyun kitabı:** alıcı profili, uygunluk ölçütleri (BANT, MEDDIC), keşif soruları, en sık 10 itiraz (fiyat, vade, taksit, kur ve mevcut tedarikçi dâhil), rakibe karşı konumlanma (iç belge), demo akışı, standart ödeme şartları ve indirim yetki sınırları, e-posta şablonları. Bir sahibi olsun, her çeyrekte gözden geçirilsin.
- **Persona kartları:** rol, hedefler, sıkıntılar, sık itirazlar, değerlendirme ölçütleri, satın alma sürecindeki yeri, mesaj açısı. Türkiye'de ekonomik alıcı KOBİ'de çoğu zaman patron veya ortaktır; kurumsal şirketlerde satın alma ve mali işler ayrı birer personadır.

Personaya göre değer önerisi tablosu, hesaplayıcı tasarımı, oyun kitabının içeriği ve persona türleri: [references/roi-oyun-kitabi-persona.md](references/roi-oyun-kitabi-persona.md)

---

## Demo senaryoları ve konuşma metinleri

### Senaryo yapısı

1. **Açılış** (2 dk): bağlam, gündem, görüşmenin hedeflerini teyit
2. **Keşif özeti** (3 dk): öğrendiklerini özetle, öncelikleri teyit et
3. **Çözüm akışı** (15-20 dk): onların sıkıntısına bağlı 3-4 temel iş akışı
4. **Etkileşim noktaları:** yalnız sonda değil, demo sırasında sorulacak sorular
5. **Kapanış** (5 dk): değeri özetle, tarihli sonraki adımı öner

### Görüşme türleri

| Tür | Süre | Odak |
|-----|------|------|
| Keşif görüşmesi | 30 dk | Uygunluk, sıkıntıyı anlamak, satın alma sürecini çıkarmak |
| İlk demo | 30-45 dk | Sıkıntıya bağlı 3-4 iş akışı |
| Teknik derinleşme | 45-60 dk | Mimari, güvenlik, KVKK ve veri yeri, entegrasyonlar, API |
| Üst yönetim özeti | 20-30 dk | İş sonuçları, getiri, stratejik uyum |

### Temel ilkeler

- **Demo keşiften sonra gelir.** Sıkıntıyı bilmiyorsan hangi özelliğin önemli olduğunu tahmin ediyorsundur.
- **Onların kullanım senaryosuna göre uyarla.** Onların terimleri, mümkünse onların verisine benzer örnek veri, onların iş akışı. Gerçek müşteri verisini demo ortamına koyma; KVKK açısından örnek veri kullan.
- **Soruya zaman bırak.** Alıcının konuşmadığı demo kapanmaz.

**Türkçe tam senaryo şablonları:** [references/demo-senaryolari.md](references/demo-senaryolari.md)

**Soğuk arama açılışları, sesli mesaj, ilk dakikadaki itirazlar ve Türkiye kuralları:** [references/soguk-arama-senaryolari.md](references/soguk-arama-senaryolari.md)

---

## Başarı hikâyesi özetleri (satış biçimi)

### Satış için olan neden farklı

Pazarlamanın başarı hikâyesi bir öykü anlatır. Satışın başarı hikâyesi temsilciye hızla ulaşılabilir kanıt verir. Kısa, sonuç odaklı ve aranabilecek biçimde etiketli tut.

### Yapı

1. **Müşteri profili:** sektör, şirket büyüklüğü, alıcının rolü
2. **Zorluk:** neyle uğraşıyorlardı (2-3 cümle)
3. **Çözüm:** neyi kurdular (1-2 cümle)
4. **Sonuçlar:** 3 belirli ölçüm (önce/sonra)
5. **Alıntı:** müşteriden tek cümle
6. **Etiketler:** sektör, kullanım senaryosu, şirket büyüklüğü, persona
7. **İzin kaydı:** müşterinin adı, logosu ve alıntısı için alınan izin, tarihi ve kapsamı (yalnız satış görüşmesi mi, sunum mu, web sitesi mi)

İzin yoksa hikâyeyi anonim kullan ("İzmir'de 40 kişilik bir lojistik firması") ve sonuçların dayandığı belgeyi sakla; müşteriye giden materyaldeki her ölçümü ispatlayabilmelisin.

### Düzen

Temsilcinin doğru hikâyeyi hemen bulabilmesi için:
- **Sektöre göre:** "Gıda toptancısı için bir örnek göster"
- **Kullanım senaryosuna göre:** "Bunu e-Fatura geçişi için kullanan birini göster"
- **Şirket büyüklüğüne göre:** "Kurumsal ölçekte bir örnek göster"

---

## Teklif (proposal)

### Yapı

1. **Kapak ve künye:** teklif numarası, tarih, müşterinin ticaret unvanı, hazırlayan kişi, **geçerlilik tarihi**
2. **Yönetici özeti:** onların sorunu, senin çözümün, beklenen sonuç (en fazla 1 sayfa)
3. **Önerilen çözüm ve kapsam:** neyi teslim edeceğin, onların gereksinimlerine eşlenmiş; kapsam dışı olanlar da yazılı
4. **Uygulama planı:** takvim, kilometre taşları, sorumluluklar
5. **Fiyat ve ticari şartlar:** kalem kalem fiyat, KDV durumu, ödeme şekli, vade, taksit, fiyat güncelleme, fatura
6. **Sonraki adımlar:** nasıl ilerlenir, onay yöntemi, karar takvimi

### Türkiye'de teklifin ticari şartları (kısa)

- **KDV'yi açık yaz.** Kurumsal tekliflerde kalemler çoğunlukla KDV hariç verilir; "Fiyatlarımıza KDV dâhil değildir" veya "KDV dâhil" ibaresini tablonun hemen altına koy ve genel toplamı ayrıca göster. Alıcı tüketiciyse fiyat tüm vergiler dâhil verilir. KDV oranını tahmin etme; mali müşavirinden al.
- **Geçerlilik süresi:** "Bu teklif [tarih] tarihine kadar geçerlidir." Enflasyon ve kur ortamında süresiz teklif, aylar sonra eski fiyattan onay riskidir.
- **Ödeme şekli ve vade:** havale/EFT, kredi kartı, taksit, vadeli ödeme; peşin ödemeye indirim veya vadeye fiyat farkı varsa açıkça. Oranları tahmin etme.
- **Fiyat güncellemesi:** Yıllık veya çok yıllı sözleşmede fiyatın ne zaman ve nasıl güncelleneceğini baştan yaz. Türkiye'de yerleşik müşteriyle (şirket dâhil) bedeli döviz cinsinden veya dövize endeksli yazmak kural olarak yasak; Türkiye'de üretilen yazılım ve SaaS TL bedelle satılır, istisnalar sınırlıdır (ör. yurt dışında üretilen yazılım) ve aykırılıkta iki tarafa da idari para cezası uygulanır (`pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` bölüm 10). İstisnanın kendi durumuna uyup uymadığını mali müşavirinle teyit et.
- **Fatura:** Faturanın e-Fatura mı e-Arşiv mi olacağını muhasebe belirler; tekliften sonra müşterinin fatura bilgilerini (ticaret unvanı, vergi dairesi, vergi kimlik numarası, adres) iste. Eşikler ve zorunluluklar için resmî kaynak ve mali müşavir.
- **Onay yöntemi:** imzalı teklif, sipariş formu veya müşterinin satın alma siparişi; hangisinin sözleşme yerine geçeceğini hukukçunla netleştir.

Örnek Türkçe teklif şablonu, fiyat tablosu, ödeme ve vade dili, e-Fatura notu ve kamuya satış: [references/turkiye-teklif-yapisi.md](references/turkiye-teklif-yapisi.md)

### Uyarlama rehberi

- Keşif görüşmelerindeki dillerini kullan
- Bahsettikleri belirli sıkıntılara atıf yap
- Yalnız ilgili başarı hikâyelerini koy (aynı sektör veya kullanım senaryosu)
- Görüştüğün kişilerin adını ve unvanını an

### Sık hatalar

- **Fazla uzun:** 10 sayfayı geçerse okunmaz. 5-7 sayfa hedefle.
- **Fazla genel:** Şablon teklif az emek işaretidir. En azından yönetici özetini uyarla.
- **Fiyatı gömmek:** Aratma. Şeffaf ve kendinden emin ol.
- **KDV, geçerlilik süresi veya vadeyi yazmamak:** Satın alma birimi teklifi geri gönderir, karşılaştırma tablosunda en pahalı görünürsün.

Kamuya satıyorsan teklif biçimini, belgeleri ve süreci ihale dokümanı ve kamu ihale mevzuatı belirler; bu skill bunları kapsamaz. Resmî bilgi: Kamu İhale Kurumu (https://www.kik.gov.tr/) → Kamu İhale Mevzuatı ve EKAP. İhale sinyallerini bulmak için `pazarlama:musteri-adayi-bulma`.

---

## Çıktı biçimi

| Materyal | Teslim |
|----------|--------|
| Satış sunumu | Slayt slayt taslak: başlık, gövde metni, konuşmacı notları |
| Tek sayfa | Tam metin ve düzen rehberi (görsel hiyerarşi, bölümler) |
| İtiraz belgesi | Tablo: itiraz, cevap, kanıt, takip sorusu |
| Canlı itiraz | Olası kaygı, temsilcinin olduğu gibi söyleyebileceği tek cevap, kanıt, takip sorusu |
| Rakip kartı | 8 bölümlü tek sayfa, her olgu kaynaklı ve tarihli, "iç belge" ibaresiyle |
| Kazanma-kaybetme raporu | Kapsam, sayı ve alıntılı bulgular, rakibe göre döküm, materyal güncellemeleri |
| Demo senaryosu | Sahne sahne süre, konuşma metni ve etkileşim noktaları |
| ROI hesabı | Girdi alanları, formüller, örnek veriyle çıktı ekranı |
| Oyun kitabı | İçindekiler ve bölümleriyle yapılandırılmış belge |
| Persona kartı | Persona başına tek sayfalık kart |
| Teklif | Bölüm bölüm metin, fiyat tablosu, ticari şartlar ve uyarlama notları |

Müşteriye giden metinlerde varsayılan "siz", iç belgelerde ekibin kendi dili.

---

## Sorulacaklar

Bağlam eksikse sor:

1. Hangi materyal gerekiyor? (sunum, tek sayfa, itiraz belgesi, teklif vb.)
2. Kim kullanacak? (satış temsilcisi, ilk temas ekibi, şirket içi destekçi, alıcı)
3. Satışın hangi aşaması için? (aday bulma, keşif, demo, pazarlık, kapanış)
4. Hedef persona kim? (unvan, kıdem, departman; KOBİ mi kurumsal mı kamu mu)
5. En sık duyduğunuz 3 itiraz hangisi?
6. Materyal müşteriye gidecek mi, yoksa iç belge mi?

---

## Araçlar

İş ortağı üzerinden satış desteği için orijinal paketin [araç listesi](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md) (İngilizce):

| Araç | Ne yapar | Rehber (İngilizce) |
|------|----------|--------------------|
| **Introw** | Orijinal pakete göre iş ortağı etkileşimi takibi, fırsat kaydı, ortak eylem planları | [introw.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/introw.md) |

Yurt dışında çalışan araçlara müşteri ve kişi verisi yüklemek kural olarak yurt dışına aktarım sayılır (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; hukuki tavsiye değildir). Türkiye'de kullanılan CRM ve muhasebe entegrasyonları için `pazarlama:gelir-operasyonlari`.

---

## İlgili skill'ler

| İş | Skill |
|---|---|
| Herkese açık karşılaştırma ve alternatif sayfaları, rakip adı kuralı, rekabet içeriği denetimi | `pazarlama:karsilastirma-sayfalari` |
| Rakip kartlarını besleyen rakip profilleri | `pazarlama:rakip-profili` |
| Aday listesi, hesap araştırması, satın alma sinyalleri (EKAP dâhil) | `pazarlama:musteri-adayi-bulma` |
| Soğuk e-posta, LinkedIn mesajı ve çok kanallı temas planı | `pazarlama:soguk-eposta` |
| Alıcı görüşmeleri, kazanma-kaybetme görüşmeleri, müşterinin sesi | `pazarlama:musteri-arastirmasi` |
| Fiyat ve paket kararları, indirim, taksit ve net gelir | `pazarlama:fiyatlandirma` |
| Teklifin kendisi (değer denklemi, garanti, bonus, ödeme yapısı) | `pazarlama:teklif-tasarimi` |
| Lead yaşam döngüsü, puanlama, yönlendirme, satış hunisi ve CRM | `pazarlama:gelir-operasyonlari` |
| Web sitesi metni ve tam yapay zekâ kokusu listesi | `pazarlama:metin-yazarligi` |
| Konumlandırma, mesaj, kanıtlar ve hitap | `pazarlama:urun-pazarlama` |
| Reklam, karşılaştırma, KVKK, ticari ileti, telif ve marka | `pazarlama:pazarlama-mevzuati` |

**[designskills](https://github.com/zstvns/design-skills) kütüphanesi (İngilizce, ayrı bir paket) kuruluysa** görsel işi ona devret:

- **collateral-design:** bitmiş taslak ve metinden sunumu veya tek sayfayı yerleştirmek için

## Uyarlama notları

Evrensel bölümler (temel ilkeler, sunum, tek sayfa, itiraz belgeleri, canlı itiraz, rakip kartı, kazanma-kaybetme analizi, ROI hesabı, demo senaryoları, başarı hikâyesi, teklif, oyun kitabı, persona kartları, çıktı biçimi, sorular, araçlar, ilgili skill'ler) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md`, marka dosyası `.agents/marka.md`/`.agents/tasarim.md` oldu ve okunacak bölümler eklendi; yeni "Türkiye'de müşteriye giden materyal" bölümü (müşteriye giden materyalin reklam sayılabilmesi, iç rakip kartı ile müşteriye giden karşılaştırma ayrımı, sözlü karşılaştırma için temkinli yol, müşteri adı ve logosunda KVKK ve marka izni, KDV gösterimi, soğuk aramada ticari ileti kuralı) `pazarlama:pazarlama-mevzuati` bağlantısıyla eklendi; itiraz kategorilerine Türk B2B itirazları (vade, taksit, kur riski, "son fiyat", "zaten tedarikçimiz var", patron onayı) eklendi; teklif yapısına geçerlilik süresi, KDV dâhil/hariç, ödeme şekli ve vade, fiyat güncellemesi, döviz uyarısı, e-Fatura notu ve kamuya satış yönlendirmesi eklendi, yeni `references/turkiye-teklif-yapisi.md` yazıldı; ROI hesabına enflasyon notu, persona tablolarına satın alma/mali işler ve KOBİ patronu eklendi; satır sınırı için ROI hesabı, oyun kitabı ve persona kartları ayrıntısı yeni `references/roi-oyun-kitabi-persona.md` dosyasına taşındı, `SKILL.md`'de özet kaldı; kazanma-kaybetme kodlamasına "ödeme şartları" kodu, soğuk arama senaryolarına İYS, ticaret unvanı, ret ve görüşme kaydı notları eklendi; başarı hikâyelerine izin kaydı ve anonim kullanım eklendi; ABD'ye özgü sağlık ve gizlilik çerçeveleri KVKK ve veri yeriyle değiştirildi; araç tablosu "(İngilizce)" işaretiyle korundu; referanslar Türkçe adla uyarlandı (`deck-frameworks.md` → `sunum-cerceveleri.md`, `one-pager-templates.md` → `tek-sayfa-sablonlari.md`, `objection-library.md` → `itiraz-kutuphanesi.md`, `demo-scripts.md` → `demo-senaryolari.md`, `cold-call-scripts.md` → `soguk-arama-senaryolari.md`, `win-loss-analysis.md` → `kazanma-kaybetme-analizi.md`); `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — sales-enablement v2.4.4 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
