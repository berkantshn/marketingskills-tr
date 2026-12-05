# Cevap biçimi ve tetiklenme düzeltmeleri — Tasarım Belgesi

- **Tarih:** 2026-12-05
- **Durum:** Onaylandı (2026-12-05)
- **Dayanak:** 2026-12-04 skill'li/skill'siz kör karşılaştırması (25 soru; skill'li 21 kazandı, okunabilirlik 3,28'e 4,16 geride) ve tetiklenme testi (80'de 75).

## 1. Amaç ve neden

Kullanıcı, skill'li cevapların her soruda kazanmasını istiyor. Karşılaştırmada skill'li cevaplar Türkiye'ye uygunluk ve doğrulukta açık ara öndeydi; kaybettiği 4 sorunun (çerez banner'ı, mağaza sayfası, pilates planı, müzik telifi) nedeni biçimdi:

- Kullanıcının istediği teslim edilebilir çıktı (kod, yapıştırılacak metin, kısa plan) ya hiç verilmedi ya hukuki açıklamanın arkasında kaldı.
- İç ayrıntılar kullanıcıya sızdı: `teyit-gerekenler.md madde 43`, `pazarlama:fiyatlandirma`, `references/...`, "139 fikir", "13 açık karar".
- Mevzuat skill'i her maddenin altına `Kaynak:` ve `Doğrulama:` satırı yazdırıyor (SKILL.md kural 3 ve "Cevap biçimi" adım 2); okuma ağırlaşıyor.
- Plan skill'i "varsayılan olarak kapsamlı ol, 8.000-12.000 kelime" diyor; tek şubeli bir işletme için 52.000 karakterlik plan çıktı.
- Mevzuat-ağırlıklı ama uygulama da isteyen soruda (çerez banner'ı) yalnız mevzuat skill'i açıldı; kodu verecek `analitik` açılmadı.

Ek olarak tetiklenme testinde 3 skill hiç açılmadı (`urun-pazarlama`, `metin-duzeltme`, `pazarlama-donguleri`) ve yorum karşılığı indirim sorusu `pazarlama-mevzuati` yerine `tavsiye-programi`'ni açtı.

## 2. Hedefler, hedef olmayanlar, anti-hedefler

**Hedefler**
- Her skill cevabı önce kullanıcının istediği çıktıyla başlar; uzunluk işin büyüklüğüne uyar.
- Kullanıcıya iç dosya adı, skill adı, referans yolu, teyit madde numarası, iç puan/şablon numarası gösterilmez.
- Mevzuat bilgisi kaynaklı kalır ama kaynaklar cevabın sonunda kısa bir listede toplanır.
- Tetiklenmeyen 3 skill ve yanlış açılan 1 durum düzelir.
- Ölçüm: kaybedilen 4 soru ve kazanılan 4 soru yeniden çalıştırılıp eski skill'siz cevaplara karşı kör değerlendirilir; tetiklenme testi yeniden çalışır.

**Hedef olmayanlar**
- Referans dosyalarındaki içerik ve kaynak satırları değişmez (Claude onları okumak için kullanıyor).
- Skill'lerin uzmanlık içeriği yeniden yazılmaz.

**Anti-hedefler**
- **Doğruluk kaybı:** Kısalma uğruna mevzuat uyarısı veya kaynak kaybolursa başarısızlıktır. Kazanılan 4 sorunun yeniden ölçümü bunu yakalar.
- **Kaynaksız hukuk:** Kaynaklar sonda da olsa cevapta bulunmalı (ilk tasarım belgesindeki "uydurma hukuk" anti-hedefi sürer).

## 3. Yaklaşım (kullanıcı seçti: 1)

| Yol | Artı | Eksi |
|---|---|---|
| **1. Her SKILL.md'ye ortak kısa "Cevap biçimi" kuralı (seçildi)** | Skill hangi projede açılırsa açılsın çalışır | 55 dosyada aynı metin; doğrulayıcı tutarlılığı korur |
| 2. Plugin hook'u ile oturum başında hatırlatma | Tek yer | Kullanıcı projesinde komut çalıştırır; skill açılmayan oturumlara da karışır |
| 3. Yönergelerdeki dosya atıflarını silmek | Sızıntının kaynağı kurur | Claude doğru dosyayı bulamaz, doğruluk düşebilir |

## 4. Tasarım

### 4.1 Ortak blok

Her `SKILL.md`'de, gövdenin ilk `##` başlığından hemen önce, birebir aynı şu blok bulunur:

```
## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.
```

Doğrulayıcı (`scripts/dogrula.py`): her `SKILL.md` bu bloğu birebir içermeli (eksik veya farklıysa **hata**). Blok metni doğrulayıcıda tek bir sabitte tutulur; ekleme bir betikle yapılır ve tekrar çalıştırılınca bloğu günceller.

500 satır sınırı: en uzun iki dosya (489, 490) blokla sınırı aşarsa bir bölümleri `references/`'a taşınır.

### 4.2 `pazarlama-mevzuati` cevap biçimi

- Kural 3 ("Her mevzuat cümlesine kaynak ekle") şöyle değişir: kaynak bilgisi `references/`'tan alınır ve **cevabın sonundaki "Kaynaklar" listesinde** (kanun/yönetmelik, madde) verilir; doğrulama tarihi madde madde değil, listenin altında tek satır ("Bilgiler <en eski tarih> - <en yeni tarih> arasında resmî metinden kontrol edildi"). Kullanıcı ayrıntılı hukuki not isterse madde başına kaynak yazılabilir.
- "Cevap biçimi" adım 2'deki "her maddenin altında `Kaynak:` ve `Doğrulama:` satırı" kaldırılır.
- Yeni kural: soru hukukun yanında uygulama da istiyorsa (banner kodu, metin, kampanya kurgusu) cevap yalnız hukukta kalmaz; ilgili skill'i de (ör. `analitik`, `donusum-takibi`, `metin-yazarligi`) açıp uygulanabilir çıktıyı verir.
- Altı aylık tarih uyarısı (kural 5) kalır.

### 4.3 `pazarlama-plani` ölçek kuralı

- "Plan ne kadar kapsamlı olmalı" ve "Çıktı biçimi"deki varsayılan değişir: tek şubeli, küçük veya tek kişilik işletmede varsayılan **kısa uygulama planı** (yaklaşık 1.000-2.500 kelime: hedef, aylık bütçe dağılımı tablosu, hafta hafta işler, ölçüm ve hukuki kontrol listesi). 13 bölümlük kapsamlı plan, kullanıcı isterse veya yatırım almış ya da ekip yönetecek bir şirket için hazırlanır.
- İç sayılar (fikir kataloğu numaraları, puanlama, "açık karar" numaraları) kullanıcıya gösterilmez; gerekiyorsa sade adıyla anılır.
- Değişiklik "Uyarlama notları"na işlenir (orijinalden bilinçli sapma).

### 4.4 Tetiklenme düzeltmeleri

- `urun-pazarlama`, `metin-duzeltme`, `pazarlama-donguleri` açıklamalarına (description) kullanıcıların doğal cümleleri eklenir: "işletme bilgilerimi hazırla / işletmemi tanıt", "bu metni düzelt / sadeleştir / kısalt", "her hafta kendiliğinden kontrol eden yapay zekâ / otomatik takip".
- `pazarlama-mevzuati` açıklamasına "yorum karşılığı indirim veya hediye olur mu" örneği eklenir.
- Açıklamalar 250 karakter sınırında kalır (doğrulayıcı kontrol eder; bkz. §4.4a).

### 4.4a Kapsam genişlemesi: skill listesi bütçesi (kullanıcı onayı 2026-12-05)

Uygulama sırasında bulundu: Claude Code skill listesini modelin bağlam penceresinin %1'i kadar bir karakter bütçesiyle gösterir; bütçe aşılınca en az kullanılan skill'lerin açıklamaları düşürülür, yalnız adları kalır (code.claude.com/docs/en/skills, "Skill descriptions are cut short"). 1 milyonluk bağlamla çalışan oturumda bile 55 skill'in 33'ü açıklamasız göründü; `urun-pazarlama` ve `pazarlama-donguleri` bu yüzden hiç açılmadı. Küçük bağlamlı modellerde ve başka plugin'lerle birlikte durum kötüleşir.

- **55 açıklama kısaltılır:** her biri en çok 250 karakter (doğrulayıcı sınırı; 1024 sınırının yerini alır). Biçim: ne işe yaradığı + insanların gerçekte kurduğu 2-3 kısa ifade; en önemli kullanım başta.
- **Kurulumda bütçe:** `install.py`, kurduğu projenin `.claude/settings.json` dosyasına `skillListingBudgetFraction: 0.03` yazar (yalnız o proje; kullanıcının daha yüksek bir değeri varsa düşürmez).
- **Ölçüm:** tetiklenme testi varsayılan modelde ve daha küçük bağlamlı bir modelde; açıklamasız görünen skill sayısı yeniden sayılır (hedef 0).

### 4.5 Ölçüm

- Kayıp 4 soru (q09, q19, q22, q23) ve kazanılan 4 soru (q01, q08, q15, q25: hukuk ağırlıklı, doğruluk kaybını yakalamak için) yalnız skill'li kolda yeniden çalışır; eski skill'siz cevaplara karşı aynı kör değerlendirme talimatıyla puanlanır.
- Başarı: kazanılan 4'ün dördü korunur (doğruluk puanı düşmez); kayıp 4'ten en az 3'ü kazanılır; yeni cevaplarda iç ayrıntı sızıntısı (dosya adı, `pazarlama:`, `references/`, `teyit`) sıfır.
- Tetiklenme testi 80 cümleyle yeniden çalışır; hedef en az 78/80.
- Tahmini maliyet: 8 skill'li cevap yaklaşık 15-20 dolar, değerlendirme ve tetiklenme birkaç dolar.

## 5. Uygulayıcıya bırakılanlar

- Bloğun ekleneceği tam satır (ilk `##` öncesi); ekleme betiğinin adı.
- Uzun iki dosyada hangi bölümün `references/`'a taşınacağı.
- Açıklamalara eklenecek cümlelerin tam metni.

## 6. Sıralama

Tek branch (`feature/cevap-bicimi`), tek PR: (a) doğrulayıcı kuralı ve blok, (b) mevzuat ve plan skill'leri, (c) açıklamalar, (d) ölçüm sonucu README/CHANGELOG'a. Ölçüm başarı ölçütünü karşılamazsa PR merge edilmeden önce kullanıcıya gösterilir.
