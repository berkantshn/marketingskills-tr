# Açılır Pencere Metin Örnekleri

Örnekler başlangıç noktasıdır; markanın ürününe, kanıtlarına ve Müşteri dili bölümüne göre yeniden yaz. Bağlam dosyasındaki **Hitap** alanına göre tek bir sütunu seç ve metni baştan sona o hitapla yaz: başlıkta "sen", düğmede "siz" olmasın. Uzun metin işi için `pazarlama:metin-yazarligi`.

Köşeli parantezler doldurulacak yerlerdir. Tutarlar enflasyonla hızla eskidiği için örneklerde "X TL" yazılıdır; kendi güncel tutarını koy.

---

## E-ticaret

| Parça | Sen | Siz |
|---|---|---|
| Başlık (ilk sipariş) | İlk siparişine %10 indirim | İlk siparişinize %10 indirim |
| Başlık (kargo) | İlk siparişinde kargo bizden | İlk siparişinizde kargo bizden |
| Alt başlık | Yeni ürünleri ve kampanyaları haftada bir e-postayla duy. İstediğin an tek tıkla çık. | Yeni ürünleri ve kampanyaları haftada bir e-postayla duyun. İstediğiniz an tek tıkla çıkın. |
| Düğme | İndirim kodumu göster | İndirim kodumu göster |
| Vazgeçme | Hayır, teşekkürler | Hayır, teşekkürler |
| Kod ekranı | Kodun: [KOD]. Sepette otomatik uygulanır. | Kodunuz: [KOD]. Sepette otomatik uygulanır. |

**Çıkış niyeti (sepette ürün varken):**

| Sen | Siz |
|---|---|
| Sepetinde [ürün] kaldı. İade süresi ve kargo bilgisi burada, aklına takılan bir şey varsa WhatsApp'tan yaz. | Sepetinizde [ürün] kaldı. İade süresi ve kargo bilgisi burada, aklınıza takılan bir şey varsa WhatsApp'tan yazın. |

**Duyuru bandı:**

- "X TL ve üzeri siparişlerde kargo ücretsiz" (koşul bandın içinde)
- "Seçili kartlara peşin fiyatına 3 taksit. [Hangi kartlar?]"
- "Bayram boyunca verilen siparişler [tarih] itibarıyla kargoya verilir."
- Kampanya bandı yalnız gerçek tarihle: "Kampanya [başlangıç]–[bitiş] tarihleri arasında geçerli."

---

## SaaS ve abonelik

| Parça | Sen | Siz |
|---|---|---|
| Başlık (lead magnet) | [Görev] için hazır kontrol listesi | [Görev] için hazır kontrol listesi |
| Alt başlık | [Sonuç] için ekibimizin kullandığı 12 adım, tek sayfada. | [Sonuç] için ekibimizin kullandığı 12 adım, tek sayfada. |
| Düğme | Listeyi gönder | Listeyi gönderin |
| Başlık (fiyat sayfası) | Hangi paket sana uygun? | Hangi paket size uygun? |
| Alt başlık | Üç soruya cevap ver, ekip büyüklüğüne göre öneri sunalım. | Üç soruya cevap verin, ekip büyüklüğünüze göre öneri sunalım. |
| Çıkış niyeti | Denemeye başlamadan önce 15 dakikalık bir tanıtım ister misin? | Denemeye başlamadan önce 15 dakikalık bir tanıtım ister misiniz? |

---

## Mobil uygulama (mobil web)

| Parça | Sen | Siz |
|---|---|---|
| Uygulama bandı | [Uygulama] uygulamada daha hızlı. Aç | [Uygulama] uygulamada daha hızlı. Açın |
| Bekleme listesi başlığı | [Özellik] geliyor, ilk sen dene | [Özellik] geliyor, ilk siz deneyin |
| Alt başlık | Yayına çıktığında tek bir e-posta göndereceğiz. | Yayına çıktığında tek bir e-posta göndereceğiz. |

---

## İçerik ve bülten

| Parça | Sen | Siz |
|---|---|---|
| Başlık (kaydırma) | Yazının yarısına geldin. Benzerleri her pazartesi e-postanda olsun mu? | Yazının yarısına geldiniz. Benzerleri her pazartesi e-postanızda olsun mu? |
| Düğme | Pazartesi bültenine katıl | Pazartesi bültenine katılın |
| Vazgeçme | Belki sonra | Belki sonra |

---

## Onay ve aydınlatma satırları

Kutular **boş başlar**, kanal başına ayrıdır, indirimle veya üyelikle tek kutuda birleştirilmez. Aydınlatma metni kutu değil, ayrı bir bağlantıdır. Kurallar: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` ve `references/kvkk.md` (hukuki tavsiye değildir).

**E-posta penceresi (sen):**

> [ ] [Marka]'dan kampanya ve yenilikler hakkında e-posta almak istiyorum.
> Kişisel verilerinin nasıl işlendiği: [Aydınlatma metni]

**E-posta ve SMS birlikte soruluyorsa (siz):**

> [ ] Kampanyalar hakkında e-posta almak istiyorum.
> [ ] Kampanyalar hakkında SMS almak istiyorum.
> Kişisel verilerinizin nasıl işlendiği: [Aydınlatma metni]

İndirim kodu, onay kutusu işaretlenmese de ekranda gösterilir. SMS ve WhatsApp onay metinlerinin ayrıntılı örnekleri için `pazarlama:sms-ve-whatsapp`.

---

## Kaçınılacak kalıplar

| Kalıp | Sorun | Yerine |
|---|---|---|
| "Hayır, para biriktirmek istemiyorum" | Suçluluk aşılayan vazgeçme (confirmshaming) | "Hayır, teşekkürler" |
| "Sadece 15 dakika kaldı!" (her ziyaretçide sıfırlanan sayaç) | Sahte aciliyet; haksız ticari uygulama sayılabilir | Gerçek bitiş tarihi ya da aciliyetsiz değer mesajı |
| "Son 2 ürün!" (stok bilgisi gerçek değilse) | Gerçeğe aykırı kıtlık | Yalnız stok sisteminden gelen gerçek sayı |
| "%70'e varan indirim" (yalnız birkaç üründe) | Gerçekte olduğundan fazla indirim izlenimi | Kapsamı doğru anlatan ifade |
| "Ücretsiz kargo!" (sepet tutarı koşulu gizli) | Koşul ana mesajda değil | "X TL ve üzeri siparişlerde kargo ücretsiz" |
| "Fırsatların gücünü keşfedin" | Çeviri ve yapay zekâ kokan kalıp | Somut yarar: "Yeni ürünleri ilk sen gör" |
| "Sadece indirim değil, aynı zamanda ayrıcalık" | Yapay zekâ kokan "sadece X değil, aynı zamanda Y" | Tek ve somut vaat |
| "Hayatınızı kolaylaştıracak bültenimize abone olun!!!" | Boş vaat, gereksiz ünlem | Ne geleceğini ve sıklığını söyle |
| Başlıkta "sen", düğmede "Abone olun" | Hitap karışıklığı | Tek hitap |
| "Abone ol ve KVKK metnini kabul et" tek kutu | Onay ile aydınlatma birleştirilmiş, kutu paketlenmiş | Ayrı onay kutusu + aydınlatma bağlantısı |
