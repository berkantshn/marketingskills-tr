# Sıralı Zenginleştirme ve Önbellek Kullanımı

Aday listesi birden çok veri sağlayıcısı, tekrarlanan sorgular veya bir kredi bütçesi gerektiriyorsa bu dosyayı yükle. Skill'in ideal müşteri profili, kaynak kaydı, iletişim doğrulama ve uyum kuralları aynen geçerlidir ([uyum-ve-kvkk.md](uyum-ve-kvkk.md)). Bu bir iş akışı tasarımıdır; yeni bir API veya kapsam vaadi değildir.

## Sağlayıcıları çağırmadan önce başarı koşulunu tanımla

Her eksik alan için gerekli girdiyi, kabul edilebilir çıktıyı, tazeliği ve en yüksek maliyeti belirle. Boş olmayan bir cevap yetmez: tahmin edilmiş bir adres, yanlış şirkete eşleşme veya eski bir ünvan kabul kuralını karşılamayabilir.

Örnek: ideal müşteri profiline uyan bir hesap için şirketin yayımladığı bir iş iletişim bilgisini bul, sonra teslim edilebilirliği ayrıca doğrula. Yalnız ad döndüren bir sağlayıcı bu görevi tamamlamış sayılmaz. İş e-postası sağlayıcıları bir şey bulamadı diye kişisel e-postalara geçme; tacir olduğu belgelenemeyen kişisel adres zaten gönderim listesine girmez.

Sağlayıcıları bu alana uygunluk, gözlenen kapsam, maliyet ve gecikmeye göre sırala. Evrensel bir Hunter/Apollo/FullEnrich sırası yoktur. Kullanıcının zaten bağlı olan araçlarını kullan; herkese açık kaynaktan elle bakmak (şirketin sitesi, Ticaret Sicili Gazetesi) da geçerli bir adımdır.

**KVKK ölçülülüğü:** Yalnız gerçekten gereken alanı iste. Bir sağlayıcı "her şeyi" döndürebiliyor diye doğum tarihi, kişisel sosyal medya veya kişisel cep telefonu gibi alanları isteme ve saklama.

## Her sağlayıcıyı değil, sırayla çalıştır

1. Girdileri normalleştir ve CRM'de zaten doğrulanmış alanlara bak.
2. İlk sağlayıcı sorgusu için tam önbellek kaydını oku.
3. Yeniden kullanılabilir kayıt yoksa sorguyu yetkili bütçe içinde yap.
4. Dönen kimliği ve alanı doğrula; kaynağı ve alınma zamanını kaydet.
5. Kabul kuralı karşılandığında dur. Karşılanmadıysa bir sonraki uygun sağlayıcıya geç.
6. Hiçbir adım kabul edilebilir sonuç vermezse satırı gerekçesiyle "çözülmedi" olarak tut. Boşlukları uydurma değerlerle doldurma.

| Sorgu sonucu | Sonraki adım |
|---|---|
| Taze, kabul edilmiş sonuç | Yeniden kullan; bu alanın sırasını durdur |
| Gerçek eşleşme yok | İlerle; istersen eşleşme yok sonucunu kısa süre önbelleğe al |
| Yanlış şirket veya kişi, geçersiz çıktı | Reddi kaydet; başka bir kaynak çözebiliyorsa ilerle |
| Kimlik doğrulama veya yetki hatası | Bağlantıyı onar; kişiyi "yok" diye etiketleme |
| İstek sınırı, zaman aşımı, sağlayıcı kesintisi | Sağlayıcının yeniden deneme önerisine ve bütçeye uy; ertele veya yetkili bağımsız bir kaynak kullan |
| Gerekli girdi eksik | Önce kimliği çöz; aynı boş girdiyle tekrar sorgu işe yaramaz |

Koşulları satır bazında uygula. Zaten doğrulanmış bir kişi için aynı alanı yeniden bulmaya kredi harcanmaz. Bağımlı adımlar önceki sonucu bekler; birbirinden bağımsız eksik alanlar sağlayıcı sınırları içinde aynı anda çalışabilir.

Clay'de sağlayıcı sırasını, girdileri ve çalışma koşullarını [waterfall belgesine](https://university.clay.com/docs/building-a-data-waterfall) (İngilizce) göre kur. Orijinal pakete göre Clay'in [iş akışı belgesi](https://university.clay.com/docs/enrichment-in-workflows) (İngilizce) bir kurulumu yayımlamak ile onu çalıştırıp kredi harcamayı ayırır. Diğer araçların kendi belgelenmiş çalışma kuralları vardır.

## Tam önbellek anahtarları

Şu boyutlardan oluşan yapılandırılmış bir anahtar kullan:

```text
çalışma alanı/hesap + sağlayıcı + uç nokta/sürüm + normalleştirilmiş girdiler + istenen alanlar/seçenekler
```

İki müşteri aynı alan adını sorgulasa bile hesap kapsamını ayrı tut. Alan adlarını tutarlı biçimde normalleştir (büyük-küçük harf, adresin ana makine kısmı, sondaki nokta); adres yolunu yalnız alan adına dayalı sorgularda at. Sağlayıcının anlamlı saydığı ayrımları koru: kişi ve şirket, alt alan adı, ülke, filtreler, e-posta yerel kısmı kuralları. Şirket adının bulanık eşleşmesi tam önbellek isabeti değildir. Türkçe şirket adlarında ı/i, ş/s, ğ/g gibi harf farklarını ve "A.Ş.", "Ltd. Şti." eklerini normalleştirme kuralını açıkça yaz; bulanık eşleşmeyi isabet sayma.

Durumu, kabul edilen alanları, kayıt kimliklerini, kaynağı, alınma zamanını, geçerlilik sonunu ve doğrulama sonucunu sakla. API anahtarlarını asla anahtarlarda veya sonuç kayıtlarında tutma. İletişim verisine erişimi kısıtla, silme ve saklama gereklerine uy (silme talebi gelen kişinin önbellek kayıtları da silinir).

- **Taze kabul edilmiş isabet:** yeni bir ücretli çağrı yapmadan yeniden kullan.
- **Süresi dolmuş isabet:** güncel kanıt gerektiren alanları yenile; geçici olarak kullanılan eski veriyi açıkça etiketle.
- **Iska:** sağlayıcıyı sorgula; bir önbellek uç noktasının belgelenmiş 404 cevabı yalnız önbellekte kayıt olmadığı anlamına gelebilir, sağlayıcının şirketi bulamadığı anlamına gelmeyebilir.
- **Olumsuz isabet:** ayrı ve genellikle daha kısa bir geçerlilik süresi uygula; girdiler değişirse eşleşme geçersizdir.
- **Hata:** işletim hatalarını "eşleşme yok" kayıtlarından ayrı tut.

Kabul edilen alanları kaynağıyla birleştir; doğrulanmış CRM verisinin üzerine boş veya daha zayıf eşleşmeleri yazma. Aynı anda gelen yinelenen sorgularda, destekleniyorsa süren tek isteği yeniden kullan; geç gelen zayıf bir sonucun daha yeni ve doğrulanmış sonucun yerini almaması için son yazmayı koru.

## Teslim ve deneme çalışması

Satır kimliği, eksik alan, sağlayıcı sırası, kabul kuralı, önbellek kararı, kaynak ve tarih, sonuç, doğrulama durumu, maliyet ve çözülmeme nedeni sütunları olan bir tablo teslim et. Kabul edilmiş alan ve doğrulanmış kişi başına maliyeti, önbellek yeniden kullanımını, eşleşme yok oranını, geçersiz eşleşme oranını ve örneklemle ölçülen doğruluğu izle. Gerçekte ölçülen tasarrufu raporla; önbellek belirli bir azalmayı garanti etmez.

Geniş bir çalışmadan önce temsilci satırlarla dene: taze isabet, süresi dolmuş isabet, gerçek eşleşme yok, belirsiz şirket, sağlayıcı hatası ve yinelenen girdi. Aynı kabul kuralı ve bütçeyle tek sağlayıcılı bir kontrol grubuyla karşılaştır. Nitelendirilmiş satırları ancak iletişim doğrulamasından sonra `pazarlama:soguk-eposta` aşamasına ver; canlı form başvurularının yönlendirilmesi için `pazarlama:gelir-operasyonlari` (henüz yayımlanmadıysa orijinal paketteki `revops`).

**Türkiye notu:** Sıralı sorgudaki sağlayıcıların çoğu yurt dışında çalışır; kişileri bu araçlarla zenginleştirmek yurt dışına aktarım sayılabilir (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; hukuki tavsiye değildir).

Orijinal pakete göre bu desenler eliasstravik'in MIT lisanslı GTM mühendisliği araç setinden uyarlanmıştır. Bu rehber mevcut sağlayıcılarla veya elle araştırmayla çalışır.
