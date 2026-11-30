# Konum Sayfaları ve Ölçüm

İstek yerel sayfaları, yapısal veriyi veya performans raporunu içeriyorsa kullan.

## Yerel müşteriye yardım eden sayfa içeriği

Müşteriye açık gerçek bir konum için şunları ver: doğru adres ve iletişim bilgisi, çalışma saatleri (bayram ve tatil saatleri dâhil), o konumda sunulan hizmetler, arama/WhatsApp/randevu bağlantıları, bilinen ulaşım ve otopark tarifi (metro, metrobüs, otobüs durağı), personel veya konum kanıtı, yararlı çevre ve hizmet bilgisi. Adresi görsel olarak değil metin olarak yaz; harita göm. Sayfaya bir konum dizininden ve ilgili hizmet sayfalarından bağlantı ver.

Ofis olmadan hizmet kapsamı için: gerçek uygunluğu, kısıtları, yol veya servis ücreti kurallarını, varsa ilgili yerel iş örneklerini ve net bir başvuru yolunu anlat. Bunun bir hizmet bölgesi olduğunu söyle. Sahte sokak adresi gösterme veya personelli bir şube ima etme.

Örnek karar: Bir klima servisinin tek bir merkezi var ve komşu iki ilçeye de hizmet veriyor. Tek bir dürüst kapsam sayfası yetebilir. Ayrı ilçe sayfaları yalnız ek yararlı bilgi veya kanıtla (o ilçede yapılmış işler, ilçeye özgü servis süresi) gerekçelenir; iki ilçe de kendiliğinden ayrı bir İşletme Profili hak etmez.

İl/ilçe sayfalarını ölçeklemeden önce kararlı bir veri kaynağını ve sayfalar arasında anlamlı farkları doğrula. Güncel [kapı sayfası kötüye kullanımı politikasını](https://developers.google.com/search/docs/essentials/spam-policies#doorway-abuse) (İngilizce) kontrol et: Google, belirli il ve ilçeleri hedefleyip kullanıcıyı tek sayfaya yönlendiren sayfaları kapı sayfası örneği sayıyor. Gerekçeli şablonları `pazarlama:programatik-seo`'ya (henüz yayımlanmadıysa orijinal paketteki `programmatic-seo`), hiyerarşiyi `pazarlama:site-mimarisi`'ne (henüz yayımlanmadıysa orijinal paketteki `site-architecture`) yönlendir; önerilen varyantlar değer katmıyorsa sayfaları birleştir.

## Yerel yapısal veri

Her gerçek konum için en özel ve doğru LocalBusiness alt türünü ve kararlı bir kimliği kullan. Sayfada görünen bilgilerle eşleştir; konum adresini, herkese açık telefonu, saatleri ve uygun olduğunda fiziksel koordinatları bağla. Hizmet verilen ilçeleri uydurma şube olarak işaretleme, gizli konut adresini JSON-LD ile yayımlama.

Önemli ayrım: Schema.org bir işletmeyi Google'ın zengin sonuç şartlarını karşılamadan da tanımlayabilir. Google'ın [LocalBusiness belgesi](https://developers.google.com/search/docs/appearance/structured-data/local-business) (İngilizce) bu arama özelliği için adres istiyor. Adres yayımlayamayan bir işletmede gizliliği koru ve zengin sonuç şartının karşılanmadığını açıkla; adres uydurma veya yalnız `areaServed` ile uygunluk vaat etme.

İşletmenin kendi hakkındaki LocalBusiness yorum işaretlemesi, sitede referanslar gösteriliyor diye yorum yıldızı kazandırmaz. Profil puanını yıldız almak için işaretlemeye aktarma.

Uygulama için `pazarlama:yapisal-veri` (Türkiye adres biçimi: ilçe `addressLocality`, il `addressRegion`, beş haneli posta kodu, `TR`, `+90` telefon). İşlenmiş sayfayı ve ilgili test araçlarını doğrula, sonra yayındaki işaretlemenin herkese açık içerikle eşleştiğini kontrol et. `<script>` etiketlerini atan bir metin çekimi, JavaScript ile eklenen JSON-LD'nin yokluğunu kanıtlamaz. Doğrulama, gösterimi veya yerel pakette sıralama değişikliğini garanti etmez.

## Müşteri sonuçlarını ölç

Konum ve dönem bazında bir başlangıç değeri tut:

| Ölçüt | Kanıt | Yorumlama sınırları |
|---|---|---|
| Nitelikli arama/randevu/talep | CRM veya işletme sahibinin doğruladığı sonuçlar | Yinelenenleri ayıkla; atıf eksik olabilir |
| Profil etkileşimleri | İşletme Profili performans dışa aktarımı | Etkileşim tamamlanmış satış değildir |
| Organik yerel sorgular/sayfalar | Search Console sorgu/sayfa raporları | Gizlilik eşikleri ve toplama ayrıntıyı sınırlar |
| Profil bağlantılarından gelen site eylemleri | Tutarlı kampanya etiketleriyle analitik | Çerez onayı, engelleyiciler ve etiketleme sayıları etkiler |
| WhatsApp ve telefon tıklamaları | Analitik olayları, WhatsApp Business istatistikleri | Tıklama, konuşmanın veya satışın gerçekleştiği anlamına gelmez |
| Yerel görünürlük | Karşılaştırılabilir sorgu/konum gözlemleri | Uzaklık, kişiselleştirme ve oynaklık önemlidir |

Profil site bağlantıları için tutarlı bir etiketleme düzeni (UTM) kullan, ama canonical konum adresini sabit tut. Yönlendirmelerin ve randevu akışlarının gereken atıf bilgisini koruduğunu test et. Ölçüm kurulumu için `pazarlama:analitik` (henüz yayımlanmadıysa orijinal paketteki `analytics`). Çağrı takibi için gerçek ve ulaşılabilir bir işletme numarasını koru ve platformun güncel telefon kurallarını doğrula; kayıtlardaki asıl numaraları körü körüne değiştirme.

Değişiklikleri karşılaştırılabilir bir dönemle, mevsimsellikle (bayramlar, yaz sezonu, okul dönemi), çalışma saati değişiklikleriyle ve hizmet kapasitesiyle birlikte değerlendir. Neyin ne zaman değiştiğini kaydet. Görünürlük artışını nedensellik veya ek gelir kanıtı değil, gözlem olarak ele al. Takip zamanlamasını kullanıcıyla belirle; evrensel bir toparlanma süresi vaat etme.
