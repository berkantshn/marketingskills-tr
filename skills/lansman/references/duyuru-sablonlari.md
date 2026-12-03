# Türkçe Duyuru ve Sürüm Notu Şablonları

Lansman, özellik duyurusu ve sürüm notu için Türkçe şablonlar. Köşeli parantezli yerleri doldur; örnek ürünler kurgusaldır. Her şablonda iki karar önce verilir:

1. **Hitap:** İşletme bilgisi dosyasındaki (`.agents/urun-pazarlama.md` → Marka sesi → Hitap) karara göre "sen" veya "siz". Bir metinde ikisini karıştırma ("Hemen deneyin, beğenmezsen iptal et" yanlış). Kanala göre farklıysa (uygulama içinde "sen", kurumsal e-postada "siz") bilinçli seç.
2. **İletinin türü:** İçinde tanıtım, fiyat veya kampanya olan e-posta ve SMS ticari elektronik iletidir; yalnız onayı İYS'de kayıtlı alıcıya gider ve iletide ret yolu ile gönderenin bilgileri bulunur. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` (hukuki tavsiye değildir).

## Yazarken kaçın

| Kokan | Yerine |
|---|---|
| "Heyecanla duyuruyoruz!" | Doğrudan değişikliği söyle: "Artık faturayı tek tıkla gönderebilirsin." |
| "Deneyiminizi bir üst seviyeye taşıyoruz" | Neyin, ne kadar değiştiği: "Rapor ekranı eskisinin yarısı sürede açılıyor" (yalnız ölçtüysen) |
| "Sadece X değil, aynı zamanda Y" | İki ayrı, somut cümle |
| "Oyunun kurallarını değiştiren", "devrim niteliğinde" | Kullanıcının bugün yapabildiği somut iş |
| Her cümle sonunda ünlem, üst üste emoji | Bir duyuruda en fazla bir ünlem; emoji kanal alışkanlığına göre ve az |
| "Değerli müşterimiz" | Hitap kararına göre ad veya doğrudan konu |

Tam kara liste: `pazarlama:metin-yazarligi` → `references/yapay-zeka-kokusu.md`. Metni bitirince yüksek sesle oku; bir insan bunu böyle söylemiyorsa yeniden yaz.

---

## 1. Değişiklik günlüğü girdisi (SaaS, "siz")

```markdown
## 1.8.0 (12 Mart)

### Eklendi
- Faturaları e-Arşiv olarak tek tıkla gönderebilirsiniz. Nasıl yapılır: [yardım bağlantısı]
- Müşteri listesini Excel'e aktarırken özel alanlar da dosyaya ekleniyor.

### Değişti
- Rapor ekranındaki tarih seçici artık son kullandığınız aralığı hatırlıyor.

### Düzeltildi
- Türkçe karakter içeren müşteri adlarında arama sonuç vermiyordu; düzeltildi.
```

Her satır müşterinin gözünden yazılır. "Refactor", "bağımlılık güncellemesi" gibi iç işler girmez. Başlık adları: [gelistirmeden-duyuruya.md](gelistirmeden-duyuruya.md) → Keep a Changelog.

## 2. Uygulama mağazası "Yenilikler" metni (mobil, "sen")

```text
Bu sürümde:
• Antrenman planını arkadaşınla paylaşabilirsin.
• Bildirim saatlerini kendin seçebilirsin.
• Bazı Android cihazlarda adım sayısının sıfırlanması düzeltildi.

Bir sorun yaşarsan Ayarlar > Destek'ten bize yaz.
```

"Hata düzeltmeleri ve performans iyileştirmeleri" tek başına bir şey söylemez; büyük bir değişiklik varsa ilk satıra koy. Mağaza metni kuralları ve sınırları: `pazarlama:uygulama-magazasi`.

## 3. Lansman duyuru e-postası (B2B SaaS, "siz")

**Konu satırı seçenekleri:**
- Tahsilat hatırlatmaları artık otomatik
- [Ürün]'de yeni: vadesi geçen faturaya kendiliğinden hatırlatma
- Ay sonu tahsilat takibini [Ürün]'e bırakın

**Gövde:**

```text
Merhaba [Ad],

Vadesi geçen faturalar için müşterilerinize artık [Ürün] hatırlatma gönderiyor. Hatırlatmanın kaç gün sonra ve hangi metinle gideceğini siz belirliyorsunuz.

Beta süresince 40 işletme kullandı; en sık istenen, hatırlatmayı WhatsApp'tan da gönderebilmekti. O da listemizde.

Kurulumu iki adımda yapabilirsiniz:
1. Ayarlar > Tahsilat'ı açın.
2. Hatırlatma günlerini seçip kaydedin.

[Hatırlatmaları açın]

Sorunuz olursa bu e-postayı yanıtlamanız yeterli.

[Ad Soyad]
[Ürün] ekibi

—
[Ticaret unvanı], [adres], [iletişim]
Bu tür e-postaları almak istemiyorsanız [buradan] ayrılabilirsiniz.
```

"40 işletme" gibi rakamlar yalnız gerçekse yazılır. Tek eylem çağrısı. Alt bilgideki gönderen bilgileri ve ret yolu ticari iletinin zorunlu öğeleridir. E-posta dizisi ve tasarım: `pazarlama:eposta-akislari`.

## 4. Beta veya erken erişim daveti (mobil, "sen")

```text
Konu: Bekleme listesinde sıran geldi

Merhaba [Ad],

[Ürün] betasına katılabilirsin. Kaydolurken bıraktığın e-postayla giriş yapman yeterli:

[Uygulamayı indir]

Beta sürümünde bazı şeyler değişebilir ve aksayabilir. Bir şey takılırsa uygulamadaki "Geri bildirim" düğmesinden yaz; her mesajı ekip okuyor.

Davet [tarih] tarihine kadar geçerli.

[Ad]
[Ürün]
```

"Erişimin açıldı" davetini yalnız erişim bilgisiyle sınırla; içine indirim, fiyat veya başka ürün tanıtımı eklersen ileti ticari iletiye döner. Henüz temin edilmiş bir hizmet olmadığı için bu davetin onaysız bilgilendirme iletisi sayılıp sayılmadığı açık soru (`pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md` → "Mesaj türü sınır durumları"); güvenli yol, bekleme listesi formunda ayrı, işaretsiz ticari ileti onay kutusu kullanmak ve tanıtım içeren her iletiyi yalnız onaylılara göndermek. Davet süresi gerçek olmalı; süre bitince davet gerçekten kapanmıyorsa tarih yazma (sahte aciliyet: `references/reklam-ve-etkileyici.md`).

## 5. Bekleme listesi formu metni

```text
[Ürün] yakında açılıyor. Sıranı ayırmak için e-postanı bırak.

[E-posta]                        [Sıramı ayır]

E-postanı, sıran geldiğinde davet göndermek için kullanırız. Ayrıntılar: [Aydınlatma metni]

☐ Kampanya ve yeniliklerden e-postayla haberdar olmak istiyorum. (İsteğe bağlı)
```

Kutu boş gelir, kaydı bu kutuya bağlama. Onay alınırsa İYS'ye aktarılır. Ayrıntı ve davet dalgaları: [turkiye-lansman-rehberi.md](turkiye-lansman-rehberi.md).

## 6. Uygulama içi duyuru (kısa)

```text
Yeni: Raporu PDF olarak indirebilirsin.
[Göster]   [Sonra]
```

Tek cümle, tek eylem. Kullanıcı kapattıysa aynı duyuruyu yeniden gösterme. Açılır pencere sıklığı ve tetikleyicileri: `pazarlama:acilir-pencereler`; ilk kullanım turu: `pazarlama:ilk-kullanim`.

## 7. E-ticaret yeni ürün lansmanı (Instagram ve e-posta, "sen")

```text
Yeni sezonun ilk ürünü geldi: el yapımı keten masa örtüsü.

Atölyemizde 12 renkte dokunuyor. İlk partide her renkten 30 adet var.

Lansman fiyatı 15 Nisan 23.59'a kadar geçerli; sonra liste fiyatına döner.
[Ürüne bak]
```

Stok ve tarih gerçek olmalı. Ürün daha önce hiç satılmadıysa üstü çizili "eski fiyat" veya tavsiye fiyatı gösterme; lansman fiyatı ve indirim duyurusunun zorunlu bilgileri için `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` bölüm 9. Fiyatlar KDV dâhil. Etkileyiciyle ortak duyuruda reklam etiketi: `pazarlama:etkileyici-pazarlama`.

## 8. LinkedIn duyurusu (kurucu ağzından, "siz" veya kişisel dil)

```text
Bugün [Ürün]'ü herkese açtık.

İki yıl önce bir muhasebe bürosunda çalışırken her ay sonu aynı tabloyu elle dolduruyorduk. [Ürün] o tabloyu banka hareketlerinden kendisi dolduruyor.

Beta sürecinde 120 büro kullandı. En çok değişen şey, ilk kurulumun 3 adıma inmesi oldu; geri bildirim veren herkese teşekkürler.

Denemek isterseniz bağlantı ilk yorumda.
```

Hikâye gerçek olmalı, rakamlar ölçülmüş olmalı. Gönderi biçimleri ve platform ayrıntısı: `pazarlama:sosyal-medya`.

## 9. Basına kısa haber notu

Türk girişim medyasına gidecek metin, kim, ne, ne zaman, neden ve bir rakam (gerçekse) ile başlayan, en fazla birkaç paragraflık bir nottur; görseller ve kurucu iletişim bilgisi eklenir. Basın bülteni yapısı ve gazeteciyle iletişim: `pazarlama:halkla-iliskiler`. Medya kapıları: [turkiye-lansman-rehberi.md](turkiye-lansman-rehberi.md).
