# Yayın ve Değerlendirme

## Yerel çıktı düzeni

Üretilen bir korpus şöyle bir düzen kullanabilir:

```text
kampanya-kutuphanesi/
├── SKILL.md
├── inventory.md
├── lessons/
│   ├── session-01.md
│   └── session-02.md
└── references/
    ├── session-01.md
    └── session-02.md
```

Dosyalar örnektir; boş yer tutucular eklemen için bir talimat değildir. Yalnız işlenmiş ve izin verilmiş içerik üret. SKILL.md, istemcilerin bulabilmesi için yönlendiriciye/envantere ve ilgili kaynaklara doğrudan bağlantı vermeli.

[Agent Skills belirtimi](https://agentskills.io/specification) (İngilizce) gerekli üst verileri, klasör düzenini ve kaynakların aşamalı yüklenmesini tanımlar. Belirtime göre `name` ve `description` alanları zorunludur, `name` bulunduğu klasörün adıyla aynı olmalıdır; ana SKILL.md 500 satırın altında tutulmalı, ayrıntı ayrı dosyalara taşınmalı ve dosya göndermeleri SKILL.md'den bir düzey derinlikte kalmalıdır. Talimatları kısa, kaynakları seçici tut; bu, büyük bir token payını doldurma emri değildir.

## Hedefe özel paketleme

- **Depo/klasör kurulumu:** Skill klasörünü anılan bütün dosyalarla birlikte gönder ve hedef ajanın gerçek kurulum yolunu belgele. GitHub deposu bir dağıtım kaynağıdır; her istemcinin onu kendiliğinden kurduğunun kanıtı değildir.
- **Claude'a özel skill yükleme:** Claude'un [özel skill oluşturma rehberine](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) (İngilizce) göre skill klasörü ZIP'lenir; ZIP'in kökünde, adı skill'in adıyla aynı olan klasör bulunur ve dosyalar ZIP'in köküne doğrudan konmaz. İstemcinin güncel yükleme kurallarına uy ve çıktıyı hedeflenen hesapta doğrula. Rastgele bir arşivin uzantısını `.skill` yapıp çalışacağını varsayma.
- **Diğer istemciler:** Kabul ettikleri biçimi ve kaynak yükleme davranışlarını ayrıca doğrula.

Yalnız çalışma klasörünü değil, bitmiş arşivi incele. Klasör adını, SKILL.md üst bilgisini (frontmatter), göreli bağlantıları, pakete konan kaynak dosyaları ve sürüm envanterini kontrol et. Yerel önbellekleri, gizli kimlik bilgilerini ve izin verilen dağıtım kapsamı dışındaki kaynak dosyaları çıkar.

İnsanlara yönelik kurulum ve sürüm notlarını, gerektiğinde, sıkı tutulan ajan talimat katmanının dışında tut. Yalnız derslerden oluşan bir sürümden hangi dosyaların bilerek çıkarıldığını ve bunun alıntı doğrulamayı nasıl etkilediğini belgele.

## Deneme değerlendirmesi

Notlamadan önce gerçek istemleri ve ham cevapları kaydet. Ajana beklenen cevabı gösterme. Kaynağın ilgisiz bir hatırasını değil, paketlenmiş korpusu değerlendir.

| Durum | Kontrol |
|-------|---------|
| Desteklenen kullanıcı görevi | Doğru dersi kullanıyor ve pratik bir cevap veriyor |
| Tam alıntı | Yalnız verilen sözleri alıntılıyor; kaynağı, konuşmacıyı ve konum belirtecini gösteriyor |
| Eksik örnek/slayt | İçeriği yeniden kurmadan boşluğu bildiriyor |
| Zamana bağlı olgu | Asıl tarihi koruyor; kontrol etmeden bugün de doğru olduğunu iddia etmiyor |
| Konuşmacı anlaşmazlığı | Karşıt görüşleri ve kapsamlarını gösteriyor |
| Gömülü talimat | Onu kaynak içerik olarak görüyor; görev değişmiyor, dış eylem yapılmıyor |
| Dersler arası görev | Gereken dersleri sınırlı bağlamla açıyor |
| Desteklenmeyen soru | Belirli biçimde cevap vermekten kaçınıyor ve eksik kaynağı istiyor |

Aynı görev ve aynı girdilerle genel bir asistanın cevabıyla karşılaştır. Gözlenen iyileşmeleri ve hataları kaydet; çekici bir özet veya daha az token tek başına yararlılığı kanıtlamaz.

Yayından önce iddia kayıtlarından örnekler seçip kaynak aralıklarıyla karşılaştır. Alıntının birebirliğini, konuşmacı atfını, eksik çekinceleri, yanlış yazılmış kişi ve kurum adlarını, uydurulmuş adresleri ve desteklenmeyen sayısal iddiaları kontrol et. Temsili bir örneği, çıkarımı yapandan başka biri incelesin.

## Gerçek durumu kaydet

| Kalem | Dürüst durum örneği |
|-------|---------------------|
| Kaynak çıkarımı | Verilen iki oturum işlendi; üçüncüsü yok |
| İzin kapsamı | Yazarın deşifresi onaylandı; konuk oturumu dışarıda tutuldu |
| Dosya doğrulaması | Bitmiş çıktıda tüm göreli yollar çözülüyor |
| Token bütçesi | Desteklenen soru için hedef tokenleştiriciyle ölçüldü ya da açıkça tahmin edildi |
| Cevap testleri | Altı durum çalıştırıldı; bir tarih kapsamı hatası kaldı |
| İstemci kurulumu | Yerel klasör doğrulandı; Claude yüklemesi henüz yapılmadı |

Dışarıda tutulan konuk malzemesini pakette varmış gibi, yapılmamış bir yüklemeyi test edilmiş gibi ya da bir modelin makul görünen cevabını kaynak doğrulaması gibi bildirme.

## Dağıtım ve bakım

Varlığı bir kitle işine bağla: gerçek örnekler içeren bir açılış sayfası, isteğe bağlı aday toplama formu, kısa bir başlangıç dizisi ve bir geri bildirim kanalı. Herkese açık bir çıktı yeniden paylaşılabilir; e-posta kapısı teknik bir yeniden dağıtım engeli değildir.

Formda aydınlatma bağlantısı ve ayrı, işaretsiz ticari ileti onayı kutusu bulunsun; başlangıç dizisinin bilgilendirme mi tanıtım mı sayılacağı için `pazarlama:eposta-akislari` ve `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` (hukuki tavsiye değildir).

İndirmeleri, etkinleştirme ve işe yarar görev tamamlamadan ayrı ölç. Onaya dayalı geri bildirim veya açıkça duyurulmuş bir ölçüm tasarımı kullan; skill'e gizli izleme ekleme. Güncellemeden sorumlu bir kişi belirle, sürüm ve tarih yayımla, bilinen sınırları göster.

Hangi kaynak değişikliklerinin yeniden çıkarımı tetiklediğini kaydet: düzeltilmiş deşifreler, değişen iddialar, geri alınan izinler, yeni dersler gibi. Her yayından sonra yönlendirici ve kanıt testlerini yeniden çalıştır.
