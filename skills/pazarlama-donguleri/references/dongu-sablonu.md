# Döngü Şablonu

Kendi pazarlama döngünü yazmak için kopyalanabilir bir şablon. Dokuz parçanın hepsini doldur. **Durum ve tekrar güvenliği**, **öz kontrol** veya **durma ve çıkış** eksik bir döngü sistem değildir; yanlış işi takvimle yapmanın bir yoludur.

Başlamadan önce bunun gerçekten bir döngü *olması gerekip gerekmediğini* kontrol et (`SKILL.md`'deki "Ne zaman döngü kurulmaz"): iş tekrarlıdır, bir sinyale bağlıdır ve her çalışmada strateji veya kreatif yön belirlemek için insan muhakemesi gerektirmez.

---

## Boş şablon (bunu kopyala)

```markdown
### <Ad> döngüsü
- **Kontrol sıklığı**: <ne sıklıkla bakar; ne sıklıkla haber almak istediğine değil, sinyalin ne hızla değiştiğine göre>
- **Harekete geçme koşulu**: <yalnız bakıp geçmek yerine gerçekten bir şey YAPMASI için neyin doğru olması gerektiği. Çoğu çalışma atlamalı.>
- **Amaç**: <bu döngünün etkilemek için var olduğu TEK sonuç>
- **Kullanılan skill'ler**: <her çalışmada hangi pazarlama skill'lerini çalıştırdığı>
- **Döngü gövdesi**:
  1. <adım; genellikle: veriyi çek / son çalışmayla karşılaştır>
  2. <adım; varsa hangi kaydın harekete geçme koşulunu aştığını bul>
  3. <adım; cevabı taslakla veya onaya sun>
- **Öz kontrol**: <harekete geçmeden ÖNCE yapılan doğrulama; sinyal gerçek mi, yoksa gürültü, bayram veya kampanya etkisi, takip hatası mı? Örneklem anlamlı olacak kadar büyük mü?>
- **Durum ve tekrar güvenliği**: <çalışmalar arasında neyi hatırladığı (son çalışma işareti, tekrar anahtarı, bekleme süresi, "zaten ele alındı" kümesi); böylece aynı işi iki kez yapmaz, aynı kişiyi tekrar rahatsız etmez>
- **Durma ve çıkış**: <ne zaman atladığı, durduğu, bir insana devrettiği veya kendini kapattığı; hatada ne yaptığı. Para harcayan veya yayımlayan her şeyden önce insan kontrol noktası.>
- **Mevzuat kontrolü**: <ileti gönderiyorsa İYS ve ret kontrolü; kişisel veriye dokunuyorsa KVKK; yayımlıyorsa reklam kuralları; yoksa "yok">
- **Çıktı**: <sonuçların gittiği yer: dosya, PR, onay bekleyen taslak, bildirim, rapor>
```

Orijinal anatomide dokuz parça vardır; **Mevzuat kontrolü** satırı bu uyarlamanın eklediği bir hatırlatmadır. Ayrıntı [dongu-korkuluklari.md](dongu-korkuluklari.md).

---

## Doldurma soruları (bu sırayla cevapla)

1. **Bu döngü hangi sonucu korur veya büyütür?** (sıralamalar, reklam verimliliği, aktivasyon, elde tutma, gelir, tavsiyeler) → *Amaç*
2. **O sinyal gerçekte ne hızla değişir?** (saatler / günler / haftalar / aylar) → *Kontrol sıklığı*
3. **Harekete geçmeye değmesi için neyin doğru olması gerekir?** (bir eşik aşıldı, yeni bir kayıt geldi, temel çizgiye göre gerileme) → *Harekete geçme koşulu*
4. **Her çalışmada hangi veriyi okur, ne üretir?** → *Döngü gövdesi* + *Çıktı*
5. **Yanlış bir sinyale göre davranmasına ne yol açar?** (gürültü, bayram ve kampanya dönemleri, enflasyonla kayan TL tutarları, takip kırılması, çok küçük örneklem) → *Öz kontrol*
6. **Kendini tekrarlamaması için neyi hatırlamalı?** (tekrar anahtarı, bekleme süresi, son çalışma işareti) → *Durum ve tekrar güvenliği*
7. **Ne zaman durmalı, atlamalı veya bir insana devretmeli?** (yapılacak iş yok, hata, harcama veya yayımlama kararı, N başarısız deneme) → *Durma ve çıkış*
8. **İleti gönderiyor, kişisel veriye dokunuyor veya bir şey yayımlıyor mu?** → *Mevzuat kontrolü*

5, 6 ve 7'yi somut olarak cevaplayamıyorsan döngü çalışmaya hazır değildir.

---

## Çalışılmış örnek (boştan doldurulmuşa)

Diyelim ki küçük işletmelere ücretsiz paketli bir ön muhasebe uygulaması satıyorsun ve kaydolup ilk faturasını hiç oluşturmayan kullanıcıları kaybetmek istemiyorsun.

```markdown
### İlk fatura aktivasyon döngüsü
- **Kontrol sıklığı**: Günlük
- **Harekete geçme koşulu**: 48 saat önce kaydolan bir kullanıcı hâlâ ilk faturasını oluşturmadı ve bu hatırlatma dizisinde değil.
- **Amaç**: Yeni kayıtların ilk değere (ilk oluşturulan fatura) ulaşma oranını artırmak.
- **Kullanılan skill'ler**: `pazarlama:ilk-kullanim`, `pazarlama:eposta-akislari`, `pazarlama:analitik`
- **Döngü gövdesi**:
  1. ~48 saat önceki kayıtları ve ilk fatura durumlarını çek.
  2. Hiç fatura oluşturmamış ve aktif hatırlatması olmayanları süz.
  3. Hedefli bir "ilk faturanı birlikte oluşturalım" iletisi taslakla (adım adım yardım bağlantısı, en sık takılınan nokta, yardım teklifi).
- **Öz kontrol**: "Fatura yok" gerçek bir aktivasyon açığı mı, yoksa bir takip açığı mı (faturalar oluşuyor ama olay kaydedilmiyor)? E-posta göndermeden önce uygulama veritabanıyla karşılaştır. Resmî tatil veya bayram haftasıysa eşiği bir gün kaydır.
- **Durum ve tekrar güvenliği**: Bu diziye kimin girdiğini izle; o zamandan beri fatura oluşturanları çıkar; aşama başına kullanıcı başına bir hatırlatma.
- **Durma ve çıkış**: Fatura oluşmadan 2 hatırlatmadan sonra dur ve kullanıcıyı genel yeniden etkileşim döngüsüne devret; e-posta göndermeye devam etme. Olay verisi bayat görünüyorsa çalışmayı tamamen atla.
- **Mevzuat kontrolü**: İleti yalnız kurulum yardımıdır; ücretli pakete geçiş teklifi, indirim veya ürün tanıtımı içermez. Mevzuat "satın alınan" değil "temin edilen" hizmetten söz ettiği için kurulumla sınırlı ileti bilgilendirme kapsamına girmeye elverişlidir, ama ücretsiz planın bu kapsamda sayıldığına dair Bakanlık açıklaması yok (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 5, `references/teyit-gerekenler.md` → "Mesaj türü sınır durumları"); güvenli yol, e-postayı İYS'de e-posta onayı olanlara göndermek, diğerlerine uygulama içi mesaj göstermek. Hukuki tavsiye değildir.
- **Çıktı**: Uygun her kullanıcı için onaya sunulmuş bir aktivasyon iletisi + günlük yeni aktivasyon sayısı.
```

Onu güvenli yapan şeye dikkat et: **öz kontrol**, bir takip hatasının aktif kullanıcılara e-posta göndermesini önler; **durum**, aynı kişiyi tekrar rahatsız etmeyi durdurur; **durma koşulu** denemeleri sınırlar ve sonsuza kadar dönmek yerine işi devreder; **mevzuat kontrolü**, yardım iletisinin farkında olmadan tanıtım iletisine dönüşmesini engeller.

Aynı kalıp diğer kitlelerde de işler: e-ticarette "ilk siparişten 30 gün sonra ikinci sipariş yok", mobil uygulamada "kurulumdan 3 gün sonra ilk antrenmanı kaydetmedi". Ölçüt ve ileti değişir, dokuz parça aynı kalır.

---

## Yayına alma listesi

Yeni bir döngüyü zamanlamadan önce doğrula:

- [ ] Dokuz parçanın hepsi dolu; özellikle öz kontrol, durum ve durma koşulu.
- [ ] Sıklık sinyalin hızına uyuyor (haftalık değişen bir sinyale her gün bakmıyorsun).
- [ ] Döngü **çoğu çalışmada hiçbir şey yapmayacak** biçimde tasarlandı; yalnız gerçek bir koşulda harekete geçiyor.
- [ ] **Para harcayan veya yayımlayan** her şeyin insan kontrol noktası var (tavanlar ve izin listesi açıkça yetkilendirilmediyse).
- [ ] İleti gönderiyorsa İYS ve ret kontrolü gönderimden önce yapılıyor; kişisel veriye dokunuyorsa KVKK kontrolü yapıldı.
- [ ] Durum, aynı işi iki kez yapmayı ve aynı kişileri tekrar rahatsız etmeyi önlüyor.
- [ ] Bir hata yolu (bayat veri → "veri bayat" diye raporla, hareket uydurma) ve elle kapatma anahtarı var.
- [ ] Zamanlama ayrıntıları için `SKILL.md`'deki "Bir döngüyü zamanlamak" bölümüne bak.

Döngü çalışmaya başlayınca ona birkaç tur ver ve "gösteriş döngüsü mü?" sorusunu sor: çıktısına göre kimse bir şey yapmıyorsa onu sil.
