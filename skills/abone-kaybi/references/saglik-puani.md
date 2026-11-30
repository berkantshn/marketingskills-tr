# Sağlık Puanı Modeli

Risk sinyallerini (giriş sıklığı, özellik kullanımı, destek talepleri, ödeme durumu) tek bir puanda toplayarak hangi hesaba ne zaman dokunulacağına karar vermek için basit bir model. Sinyallerin listesi ana skill'deki "Risk sinyalleri" tablosundadır.

---

## Ölçeği eşitle

Ağırlıklı sinyallerden basit bir sağlık puanı (0-100) kur. Ağırlık uygulamadan önce her bileşeni **aynı 0-100 ölçeğine** çevir; yüksek puan daha sağlıklı demek olsun. Ham kullanım, memnuniyet ve ödeme değerlerini ürününe özgü, yazılı kurallarla çevir; giriş sayısını, 1-5 arası memnuniyet puanını ve bir yüzdeyi doğrudan toplama. Aşağıdaki ağırlıklar yalnız bir başlangıç örneğidir, doğrulanmış churn tahmini değildir.

Çevirme kuralına örnek (ürününe göre değiştir):

| Ham sinyal | 0-100 çevrimi |
|------|------|
| Son 14 günde giriş günü | 0 gün = 0, haftada 3 gün ve üstü = 100, arası doğrusal |
| Ana özellik kullanımı | Son 30 günde hiç = 0, her hafta = 100 |
| Destek memnuniyeti (1-5) | 1 = 0, 5 = 100 |
| Ödeme sağlığı | Son 90 günde ret yok = 100, kurtarılmış ret = 60, açık ret = 0 |

## Eksik veri kuralı

Eksik veya bayat sinyali otomatik olarak sağlıklı ya da sıfır sayma, "yok" say. Puanı kullanmadan önce tazelik süresi ve en düşük kapsama kuralı belirle. Kural kısmi puana izin veriyorsa `toplam(ağırlık × gözlenen puan) / toplam(gözlenen ağırlıklar)` hesapla ve yanında kapsamayı (gözlenen ağırlıkların toplamı) raporla; izin vermiyorsa "yetersiz veri" döndür. Hiç sinyal yoksa puan da yoktur.

Örnek: Yalnız giriş (80) ve özellik kullanımı (60) varsa `(0,30×80 + 0,25×60)/0,55 = 70,91`, kapsama %55. Kapsama kuralını karşılamadan bu kısmi puana bakıp hesabı "sağlıklı" diye işleme.

Bireysel 0-6 tavsiye puanı "kötüleyen" (detractor) demektir; toplu NPS (-100 ile 100 arası) farklı bir ölçüdür.

Gainsight'ın ölçü ağırlıkları belgesi, eksik ölçülerde ağırlığın nasıl yeniden dağıtılacağını anlatır: [Measure Weights in Scorecards](https://support.gainsight.com/gainsight_nxt/05Scorecards/02Admin_Guides/Measure_Weights_in_Scorecards) (İngilizce).

## Tam veriyle örnek model

```
Sağlık puanı = (
  Giriş sıklığı puanı     × 0,30 +
  Özellik kullanım puanı  × 0,25 +
  Destek memnuniyeti      × 0,15 +
  Ödeme sağlığı           × 0,15 +
  Etkileşim puanı         × 0,15
)
```

Üç kitlede "etkileşim" farklı şeydir: SaaS'ta ekip arkadaşı davet etmek veya entegrasyon kurmak, mobil uygulamada haftalık seri (streak) veya bildirime tepki, e-ticaret abonelik kutusunda teslimat tercihini düzenlemek veya ürün değiştirmek.

## Kademeler

Puan çevrimlerini ve müdahale eşiklerini, sonradan gözlenen yenileme ve churn sonuçlarıyla doğrulamadan işe koşma; aşağıdaki kademeler örnektir.

| Puan | Durum | Eylem |
|-------|--------|--------|
| 80-100 | Sağlıklı | Üst pakete geçiş fırsatı |
| 60-79 | Dikkat | Önleyici kısa temas |
| 40-59 | Risk altında | Müdahale kampanyası |
| 0-39 | Kritik | Birebir iletişim |

Müdahale iletilerinde bilgilendirme ile ticari ileti ayrımına dikkat et: "Kullanmıyorsun, sana indirim" iletisi ticari iletidir ve önceden onay ister (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`; hukuki tavsiye değildir).

## Doğrulama

- Puanı geriye dönük test et: Son 6-12 ayda iptal eden hesapların iptalden önceki puanları, kalanlarınkinden belirgin biçimde düşük mü?
- Yanlış alarmı izle: "Kritik" denip yenileyen hesap oranı yüksekse eşikleri veya ağırlıkları gözden geçir.
- Ağırlıkları her çeyrek, yeni churn verisiyle yeniden kontrol et.
