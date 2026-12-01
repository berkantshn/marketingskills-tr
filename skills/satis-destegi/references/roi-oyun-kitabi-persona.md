# ROI Hesabı, Satış Oyun Kitabı ve Alıcı Persona Kartları

Satış ekibinin her satışta yeniden kullandığı üç temel materyal: getiri (ROI) hesabı ve personaya göre değer önerisi, satış oyun kitabı (playbook) ve alıcı persona kartları. Müşteriye giden hesap ve metinlerde iddialar kanıtlanabilir olmalı (`SKILL.md` → "Türkiye'de müşteriye giden materyal").

---

## ROI hesabı ve değer önerisi

### Hesaplayıcı tasarımı

**Girdiler** (alıcının verdiği mevcut durum):
- Elle yapılan işlere harcanan süre
- Mevcut araç ve hizmet maliyetleri
- Hata oranları, gecikmeler veya verimsizlik ölçümleri
- Ekip büyüklüğü

**Hesap** (değer formülün):
- Haftada, ayda, yılda kazanılan süre
- Maliyet düşüşü (araç, iş gücü, hata)
- Gelire etkisi (daha hızlı tahsilat, daha yüksek dönüşüm)

**Çıktılar** (alıcının gördüğü):
- Yıllık getiri oranı
- Ay olarak geri dönüş süresi
- 1-3 yıllık toplam değer

**Türkiye notu:** Yüksek enflasyonda 3 yıllık nominal TL toplamları alıcıya şişirilmiş görünür ve hızla eskir. Değeri önce saat ve kişi olarak göster, TL karşılığını "bugünkü fiyatlarla" diye etiketle, geri dönüş süresini ay olarak ver. Hesaplamayı gösterilen ve alıcının kendi rakamlarıyla değiştirebileceği biçimde kur; temkinli varsayım kullan.

### Personaya göre değer önerisi

| Persona | Önemsediği | Öne çıkar |
|---------|------------|-----------|
| Bilgi işlem müdürü / teknik lider | Mimari, ölçek, güvenlik, ekip hızı, entegrasyon | Teknik sağlamlık, entegrasyon derinliği |
| Satış direktörü | Satış hunisi, hedef tutturma, temsilci verimliliği | Gelire etki, temsilci başına kazanılan süre |
| Patron / CFO / mali işler | Toplam maliyet, geri dönüş süresi, nakit akışı, risk | Getiri, maliyet düşüşü, öngörülebilir ödeme |
| Son kullanıcı | Kullanım kolaylığı, günlük iş akışı, öğrenme süresi | Kazanılan süre, ortadan kalkan sıkıntı |

### Uygulama seçenekleri

- **Elektronik tablo (Excel, Google E-Tablolar):** En hızlı; her satışa göre kolay uyarlanır. Uzaktan satışa uygun.
- **Web aracı:** Daha cilalı, lead toplar, ölçeklenir. Satış hacmi yüksekse değer. Tasarımı için `pazarlama:ucretsiz-araclar`; e-posta toplarken onay ve aydınlatma için `pazarlama:lead-miknatisi`.
- **Sunum içinde:** Getiri hikâyesi sunumun içinde. Üst yönetim sunumlarına uygun.


---

## Satış oyun kitabı (playbook)

### İçinde ne olur

- **Alıcı profili:** kime satıyorsun, hedefleri ve sıkıntıları
- **Uygunluk ölçütleri:** BANT, MEDDIC veya kendi çerçeven
- **Keşif soruları:** senaryo değil, konuya göre düzenlenmiş
- **İtiraz cevapları:** en sık 10 itiraz ve cevapları (fiyat, vade, taksit, kur ve mevcut tedarikçi dâhil)
- **Rekabette konumlanma:** her rakibe karşı nasıl kazanıldığı (iç belge)
- **Demo akışı:** her persona için önerilen sıra
- **Teklif ve ticari şartlar:** standart ödeme şekilleri, vade ve indirim yetki sınırları (temsilci neye kendi onay verebilir, neye yönetici)
- **E-posta şablonları:** takip, teklif, hatırlatma, vedalaşma (soğuk e-posta için `pazarlama:soguk-eposta`)

### Ne zaman hazırlanır

- **Yeni ürün lansmanı:** temsilcilerin tek bir doğru kaynağa ihtiyacı var
- **Yeni pazar segmenti:** farklı alıcılar farklı yaklaşım ister
- **Yeni işe alım:** oyun kitabı işe alışma süresini belirgin biçimde kısaltır

### Canlı tutmak

Güncellenmeyen oyun kitabı ölür. Her çeyrekte gözden geçir, en iyi temsilcilerden görüş al, eskiyeni çıkar. Bir sahibi olsun; sahibi olmayan belge çürür.

---

## Alıcı persona kartları

### Kart yapısı

| Alan | Açıklama |
|------|----------|
| Rol / unvan | Sık görülen unvanlar ve raporlama yapısı |
| Hedefler | Onun için başarı neye benziyor |
| Sıkıntılar | Her gün onu ne zorluyor |
| Sık itirazlar | Bu rolden duyacağın 3-5 itiraz |
| Değerlendirme ölçütleri | Çözümleri neye göre yargılıyor |
| Satın alma süreci | Karardaki rolü, kimi etkiliyor |
| Mesaj açısı | En çok karşılık bulan tek cümle |

### Persona türleri

- **Ekonomik alıcı:** Parayı onaylar. Getiriyi ve riski önemser. KOBİ'de çoğu zaman patron veya ortak.
- **Teknik alıcı:** Ürünü değerlendirir. Yetenekleri ve entegrasyonu önemser.
- **Satın alma / mali işler:** Teklifleri karşılaştırır, ödeme şartlarını ve vadeyi pazarlık eder, faturayı ve sözleşmeyi takip eder.
- **Son kullanıcı:** Her gün kullanır. Kolaylığı ve iş akışına uyumu önemser.
- **Şirket içi destekçi (champion):** İçeride savunur. Senin yerine satış yapmak için malzemeye ihtiyacı var.
- **Engelleyici:** Satın almaya karşıdır. Kaygısını anla ki etkisini azaltabilesin.
