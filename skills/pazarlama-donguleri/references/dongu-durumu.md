# Döngü Durumu ve Çalışma Günlüğü

Tekrar güvenliği (idempotency), ancak döngü çalışmalar arasında ne yaptığını hatırlayabiliyorsa gerçektir. Bu dosya o hafızanın nerede tutulacağını ve çalışmaların nasıl günlüğe yazılacağını anlatır; böylece döngüler aynı işi iki kez yapmaz, aynı kişileri tekrar rahatsız etmez, aynı sorunu tekrar bildirmez.

## Durum nerede tutulur

Her döngünün durumunu `.agents/donguler/` altında bir dosyada sakla; bu, işletme bilgisi dosyası `.agents/urun-pazarlama.md` ve `.agents/dinleme-kaynaklari.md` ile aynı `.agents/` düzenidir. Döngü başına bir durum dosyası:

```
.agents/donguler/<dongu-adi>.json     # döngünün hafızası
.agents/donguler/<dongu-adi>.log      # yalnız sona eklenen çalışma günlüğü
```

Dosya adında Türkçe karakter kullanma (`kayip-sinyali.json`, `sinyal-tarama.json`).

Zamanlayıcın veya platformun kendi tekrar önleme ya da imleç saklama alanını sunuyorsa onu kullan; önemli olan dosya değil, kalıcı durumdur. Durumu asla yalnız bellekte tutma: yeniden başlayınca unutan bir döngü kendini tekrarlar.

**Bulut görevlerinde dikkat:** Claude Code'un bulut zamanlanmış görevleri resmî belgeye göre yerel dosyalara erişmez ve deponun temiz bir kopyasıyla başlar (https://code.claude.com/docs/en/scheduled-tasks, İngilizce). Durum dosyaları depoya işlenmiyorsa (commit edilmiyorsa) her çalışma sıfırdan başlar. Ya durumu depoya işle ya da harici bir depolama kullan. Durum dosyasında kişisel veri olmadığından (aşağıda) depoya işlemek bu açıdan güvenlidir; yine de deponun kimlerle paylaşıldığını kontrol et.

## Ne saklanır

Durum dosyası, döngünün kendini tekrarlamaması için gereken her şeyi tutar:

```jsonc
{
  "dongu": "kayip-sinyali",
  "son_calisma": "2026-07-01T09:00:00+03:00",
  "imlec": "2026-06-30T23:59:59+03:00",          // yüksek su işareti: yalnız bundan yenileri işle
  "islenenler": ["hesap_1042", "hesap_1077"],     // üzerinde zaten işlem yapılan tekrar anahtarları
  "bekleme_sureleri": {                           // kayıt -> yeniden uygun olacağı zaman
    "hesap_1042": "2026-07-15T00:00:00+03:00"
  },
  "acik_isler": ["deney_fiyat_v3"],               // şu an açık olan işlemler veya testler
  "sayaclar": { "hesap_1042_deneme": 2 }          // ör. ödeme kurtarma veya geri kazanım deneme sayıları
}
```

- **imlec (yüksek su işareti):** neyin işlendiğinin üst sınırı (bir zaman damgası veya son kimlik). Döngü yalnız bunun ötesindeki kayıtlara bakar.
- **islenenler:** üzerinde işlem yapılmış kayıtların tekrar anahtarları; yeniden çalışmalar bunları atlar.
- **bekleme_sureleri:** kayıt başına bastırma pencereleri; pencere içinde kimseyle yeniden temas kurulmaz.
- **acik_isler:** açık kalemler (süren testler, devam eden müdahaleler); döngü bunlarla çakışan yeni bir iş başlatmaz.
- **sayaclar:** durma koşullarını yöneten deneme sayıları (ör. "iki geri kazanım e-postasından sonra dur").

Durumu küçük tut ve buda: `islenenler` ve `bekleme_sureleri` kayıtlarını pencereleri geçince sil. Bu, KVKK'nın "gerektiği kadar saklama" ilkesiyle de uyumludur (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; hukuki tavsiye değildir).

Ret ve engel listesi bu dosyada tutulmaz; o kalıcı bir kayıttır ve CRM'de veya gönderim aracının engel listesinde yaşar (`pazarlama:soguk-eposta`, `pazarlama:eposta-akislari`). Durumu sıfırlamak ret kaydını asla silmez.

## Tekrar güvenliği kalıpları

- **Yüksek su işareti:** yalnız `imlec`'ten yeni kayıtları işle; başarılı bir çalışmanın sonunda `imlec`'i ilerlet. Yeniden çalıştırmak güvenlidir, aynı kaydı tekrar işlemez.
- **Tekrar kümesi:** bir kayıt üzerinde işlem yapmadan önce anahtarını `islenenler` içinde ara; işlemden sonra ekle.
- **Bekleme haritası:** bir kişiyle veya hesapla temas kurmadan önce `bekleme_sureleri` içindeki kaydına bak; temastan sonra ayarla.
- **Açık iş koruması:** çakışmaması gereken bir işe (test, müdahale) başlamadan önce `acik_isler`'e bak.

## Çalışma günlüğü

İşlem yapsın yapmasın her çalışma için bir satır ekle. Bu hem denetim izidir hem de gösteriş döngüsü dedektörüdür.

```
2026-07-01T09:00+03:00  kontrol=312  eylem=2  not="2 hesap yeni risk altında, müdahaleler onaya sunuldu"
2026-07-02T09:00+03:00  kontrol=298  eylem=0  not="işlem yok"
2026-07-03T09:00+03:00  kontrol=305  eylem=0  not="işlem yok"
```

En azından zaman damgası, kaç kaydın kontrol edildiği, kaçında işlem yapıldığı ve kısa bir not yaz. Günlükle iki soruyu cevapla:

- **Gösteriş döngüsü mü?** Haftalardır her çalışma `eylem=0` ise ve kimse yokluğunu fark etmiyorsa, ya da her çalışmada işlem yapıyorsa (gürültü kovaladığının işareti), döngüyü yeniden düşün.
- **Aynı işi iki kez yaptı mı?** İki çalışmanın aynı kayıt üzerinde işlem yapması, tekrar kümesinin veya bekleme haritasının çalışmadığını gösterir.

## Güvenle sıfırlamak ve geriye dönük çalıştırmak

- Bir döngüyü **sıfırlamak** için `imlec` ve `islenenler`'i temizle, ama `bekleme_sureleri`'ni koru; böylece sıfırlama yakın zamanda temas kurulan kişilere yeniden yazmaz.
- **İlk çalışmada** (henüz durum yokken) yüksek su işaretini bütün geçmişi işlemek yerine "şimdi"ye ayarla; yoksa geçmişteki her kayda birden gönderim yaparsın. Gerçekten geriye dönük çalıştırmak istiyorsan önce bir deneme çalışması yap (neyi yapacağını günlüğe yaz, hiçbir şey yapma) ve bekleme sürelerine uy. Gönderen döngülerde geriye dönük çalışmadan önce bütün alıcıların İYS durumunu yeniden kontrol et; eski bir listede ret etmiş kişiler olabilir.
- Durum dosyalarına ve günlüklere ham kişisel veri yazma; kimlik veya karma değer kullan ([dongu-korkuluklari.md](dongu-korkuluklari.md)).

## Oturum sonu: kararlar ve öğrenilenler

Durum dosyası döngünün kendini tekrarlamasını önler. Ekibin geri kalanının veya bir sonraki taslak oturumunun, döngünün bulduklarından öğrenmesine yardım etmez. İşlem yapan her çalışmayı ve bir döngü üzerindeki her elle çalışma oturumunu kısa bir oturum sonu adımıyla kapat:

1. **Çalışma günlüğüne 1-3 karar yaz.** Karar, bundan sonra olacakları değiştiren bir şeydir: "rakip marka reklam grubu yeni açılış sayfası hazır olana kadar durduruldu", "B varyantı kontrol olarak kaldı", "Ekşi Sözlük dinleme kaynaklarından çıkarıldı". Hiçbir şeyi değiştirmeyen olağan çalışmalara karar satırı yazılmaz; günlükteki "işlem yok" yeterlidir.
2. **Açık kalemleri not et.** Sonraki çalışmaya devreden işleri (hâlâ veri toplayan bir test, bekleyen bir onay) durum dosyasındaki `acik_isler`'e yaz; böylece sonraki çalışma baştan başlamak yerine onları ele alır.
3. **Sonraki çeyrekte de geçerli olacak öğrenilenleri öner.** Çalışma, gelecekteki taslakları veya planları değiştirmesi gereken bir ders ürettiyse `.agents/urun-pazarlama.md` içindeki **Öğrenilenler** tablosu için bir satır öner (biçim ve kurallar `pazarlama:urun-pazarlama` skill'inde, "Öğrenilenleri yönetmek"). Yalnız bitmiş bir testle ya da iki veya daha fazla çalışmada veya kampanyada görülen bir örüntüyle desteklenen dersleri öne çıkar. Tek seferlik sonuçlar çalışma günlüğünde kalır.
4. **Önerileri kullanıcıya göster.** Öğrenilenler her skill'in okuduğu ortak bağlamdır; onayla eklenir, zamanlanmış bir çalışma onları asla sessizce yazmaz.
5. **Çalışmanın çürüttüğünü emekliye ayır.** Bir çalışmanın sonucu aktif bir öğrenilenle çelişiyorsa, nedeniyle birlikte durumunu `emekli` yapmayı öner.

Kararlı bir çalışma günlüğü satırı örneği:

```
2026-10-15T09:00+03:00  kontrol=42  eylem=3  not="2 yorgun reklam yenilendi; 1 öğrenilen önerildi"
  karar: müşteri yorumu videosu kontrol olarak kaldı (TO %1,9 ve %1,1; her biri 6.800 gösterim)
  karar: statik karusel konsepti durduruldu (3 tur, kazanan yok)
  ogrenim-onerisi: "Meta'nın soğuk kitlelerinde müşteri yorumu kancaları özellik tanıtımını yeniyor" (2 kampanya)
```

Çalışma günlüğü tam kayıt olarak kalır. Öğrenilenler tablosu, bir sonraki işi şekillendirmesi gereken kısa ders listesini tutar.
