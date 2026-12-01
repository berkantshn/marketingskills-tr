# Konu Satırı

Konu satırı e-postanın okunup okunmayacağını belirler. Veriler beklenmedik bir şey söyler: **kısa, sade ve satış kokmayan konu satırları açık farkla kazanır.**

Aşağıdaki sayılar orijinal pakete göredir ve İngilizce gönderimlerden gelir (kaynak olarak Lavender, Gong ve Belkins anılır; hepsi satış araçları veya ajanslarıdır). Türkçe gönderimler için yayımlanmış karşılaştırılabilir veri bulunamadı; yönü yol gösterici say, rakamları kendi testlerinle doğrula.

## Uzunluk: 2-4 kelime

- Orijinal pakete göre 2 kelimelik konu satırları 5 kelimeliklerden yaklaşık %60 daha fazla açılıyor (Lavender).
- 2'den 4 kelimeye çıkmak cevapları yaklaşık %17,5 düşürüyor.
- 2-4 kelimelik konu satırlarında açılma ~%46, 10 kelimelikte ~%34 (Belkins, 5,5 milyon e-posta).
- Mobil cihazlar konu satırını 30-35 karakterde keser; kısalık pratik bir zorunluluk.

Türkçe eklemeli olduğu için "pipeline forecast for Q2" gibi bir İngilizce konu Türkçede çoğu zaman iki kelimeye sığar ("çeyrek tahmini"). 2-3 kelime hedefle.

## Sade ve içerikle uyumlu

Orijinal paket, bir satıcıdan değil bir meslektaştan gelmiş gibi görünen konu satırlarının açılmayı iki katına çıkardığını aktarır (Gong); alıcı açmadan önce e-postayı kafasında sınıflandırır ve satış gibi görünen elenir.

Türkiye'de bunu "şirket içi yazışma taklidi" olarak değil, **sade ve dürüst konu satırı** olarak uygula: konu satırı e-postanın gerçek konusunu söylemeli. Ticari iletinin niteliği içerikten açıkça anlaşılmıyorsa e-postada konu satırında belirtilmesi gerekir (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`; hukuki tavsiye değildir). Konu satırı ile gövde birbirini tutuyorsa ve gövde ne sattığını açıkça söylüyorsa bu sorun olmaz. Sahte "Ynt:" / "İlt:", var olmayan bir toplantıya veya siparişe atıf, alıcının iç ekibinden geliyormuş izlenimi yasaktır. Orijinaldeki "iç yazışma kamuflajı" ilkesinin ne olduğu ve Türkiye'de neden riskli olduğu: [abd-taktikleri-turkiye-riskleri.md](abd-taktikleri-turkiye-riskleri.md).

**İyi örnekler:**

| Durum | Konu satırı |
|---|---|
| Pazaryeri mutabakatı | hepsiburada mutabakatı |
| E-fatura geçişi | e-fatura geçişi |
| Yeni şube veya depo | yeni depo |
| İşe alım sinyali | satış ekibi alımı |
| Abonelik uygulaması | deneme sonrası iptaller |
| İade oranı | iade oranları |
| Fuar sonrası | fuardaki konuşmamız (yalnız gerçekten konuştuysanız) |
| Fiyat sayfası analizi | yeni fiyat sayfanız |
| Teklif süreci | teklif süreci |
| Üst yönetime | bir soru, kısa bir not, [projenin adı] |

## Büyük-küçük harf

Orijinal pakete göre tamamen küçük harfli konu satırları en yüksek açılmayı alıyor (Gong, 85 milyonun üzerinde e-posta); küçük harf daha kişisel görünür. Türkçede küçük harf kullanırken özel adları da küçük yazmak kabul edilen bir üsluptur ("hepsiburada mutabakatı"); marka adının yanlış yazıldığı izlenimi verecekse özel adı büyük harfle yaz. Türkçe karakterleri (ı, ş, ğ, ü, ö, ç) koru; "mutabakati" gibi karaktersiz yazım özensiz görünür.

## Kişiselleştirme: ad değil bağlam

- Orijinal pakete göre kişiselleştirilmiş konu satırları açılmayı %26-50 artırıyor, ama türü önemli.
- **Konu satırında alıcının adı → yaklaşık %12 daha az cevap.** Otomasyon sinyali verir.
- **Bağlamla kişiselleştirme işe yarar:** sorun, rakip, tetikleyici olay, sektör meselesi.
- `{ad}` yerine `{sorun}`, `{tetikleyici}`, `{ortak nokta}` kullan.

## Soru: yalnız çok somutsa

Veriler çelişiyor: Belkins soruların iyi çalıştığını, Lavender açılmayı %56 düşürdüğünü söylüyor. Çözüm: **somut bir sorun sorusu çalışır** ("iade kesintileri?"), **genel soru çalışmaz** ("kısa bir soru?", "15 dakikanız var mı?"). Varsayılan olarak düz ifade kullan.

## Kaçınılacaklar

Etki rakamları orijinal pakete göredir:

| Kalıp | Etki |
|---|---|
| Satış dili ("artırın", "kazanın", "yatırım getirisi") | Açılmada yaklaşık -%17,9 |
| Aciliyet ("acil", "hemen", "son fırsat") | Açılma %36'nın altında |
| Fazla noktalama ("!!!", "??") | Açılmada yaklaşık -%36 |
| Sayı ve yüzde | Açılmada yaklaşık -%46 |
| Emoji | B2B'de ciddiyeti zedeler |
| Konu satırında ürün tanıtımı | Cevaplarda yaklaşık -%57 |
| Boş konu satırı | Açılma +%30 ama cevap -%12 |
| Spam tetikleyicileri ("ücretsiz", "garanti", "kaçırmayın", "şimdi kazanın") | Teslim edilebilirlik riski |
| Sahte "Ynt:" / "İlt:" | Güveni yok eder, iletinin niteliğini gizler |
| Bayram veya yılbaşı tebriği gibi görünen tanıtım | Kutlama görünümlü tanıtım da ticari iletidir (`references/iys-ticari-ileti.md`) |

## Üst yönetim için konu satırı

Orijinal pakete göre üst düzey yöneticiler günde yüzlerce e-posta alır ve saniyeler içinde karar verir; filtreyi geçen e-postaya diğer çalışanlardan yaklaşık %23 daha sık cevap verirler (%6,4 cevap oranı).

İşe yarayan: çok kısa, insani, abartısız. "{şirketin girişimi}", "bir soru", "yeni depo", belirli bir projeye veya tetikleyici olaya atıf. Satış kokan her şey anında elenir.
