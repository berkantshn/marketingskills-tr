# Uzman Paneli Puanlaması

Yedi turdan sonra ek bir kalite kapısı olarak kullan (bkz. SKILL.md). Önemli metinlerde (açılış sayfası, lansman e-postası, satış sayfası) birden çok uzman gözüyle yapılan inceleme, tek bakış açısının kaçırdığını yakalar.

## Nasıl işler

1. **Metin türüne uygun 3-5 uzman persona kur**
2. **Her persona metne kendi alanında 1-10 arası puan verir**
3. **Somut eleştirileri topla:** yalnız puan değil, neyin düzeltileceği
4. **Geri bildirime göre düzelt:** en düşük puanlı alanlardan başla
5. **Düzeltmeden sonra yeniden puanla:** her persona en az 7, panel ortalaması en az 8 olana kadar tekrarla

## Önerilen paneller

**Açılış sayfası metni:**
- Dönüşüm odaklı metin yazarı (açıklık, CTA gücü, fayda sıralaması)
- Arayüz metni yazarı (taranabilirlik, bilişsel yük, kullanıcı akışı)
- Hedef müşteri personası (Bu bana mı sesleniyor? Güveniyor muyum?)
- Marka stratejisti (ses tutarlılığı, konumlandırma doğruluğu)

**E-posta akışı:**
- E-posta pazarlama uzmanı (konu satırı, açılma ve tıklanma)
- Metin yazarı (kanca, hikâye, ikna)
- İstenmeyen posta filtresi analisti (teslim edilebilirliği bozan işaretler, tetikleyici kelimeler) ve ticari ileti uyumu (onay, ret yolu; `pazarlama:eposta-akislari`)
- Hedef müşteri personası (ilgi, değer, abonelikten çıkma riski)

**Satış sayfası / uzun metin:**
- Doğrudan satış metin yazarı (teklif yapısı, itirazların karşılanması, aciliyet)
- Şüpheci alıcı personası (kanıt açıkları, güven sorunları, kuşku uyandıran yerler)
- Editör (akış, okunabilirlik, kısalık)
- SEO uzmanı (anahtar kelime kapsamı, arama niyetine uyum)

**Ürün sayfası veya pazaryeri ürün kartı:**
- E-ticaret metin yazarı (başlıkta ürünün ne olduğu, açıklamada müşterinin sorduğu sorular)
- Kararsız alıcı personası (ölçü, malzeme, kargo, iade ve taksit bilgisi yerinde mi?)
- Editör (TDK yazımı, birim ve sayı biçimi)

Reklam, indirim veya "ücretsiz" iddiası taşıyan metinde panele **mevzuat gözüyle okuyan** bir persona ekleyebilirsin: kanıtsız üstünlük, koşulu gizlenmiş "ücretsiz", tarihsiz indirim. Bu persona hukuki görüşün yerini tutmaz; bulduğunu `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` ve `references/indirim-ve-fiyat.md` ile karşılaştır (hukuki tavsiye değildir).

## Puanlama ölçeği

| Puan | Anlamı |
|---|---|
| 9-10 | Yayına hazır. Anlamlı bir iyileştirme kalmadı. |
| 7-8 | Güçlü. Yalnız küçük dokunuşlar. |
| 5-6 | İşini görüyor ama belirgin boşlukları var. Bir tur daha gerekli. |
| 3-4 | Ciddi sorunlar var. Büyük düzeltme gerekli. |
| 1-2 | Temelden bozuk. Yaklaşımı yeniden düşün. |

## Ne zaman kullanılır

- **Her zaman:** lansman metni, fiyat sayfası, yüksek trafikli açılış sayfası
- **Önerilir:** e-posta akışı, satış sayfası, reklam metni
- **İsteğe bağlı:** blog yazısı, sosyal medya içeriği, iç belgeler
- **Atla:** hızlı güncellemeler, küçük düzeltmeler, düşük riskli içerik
