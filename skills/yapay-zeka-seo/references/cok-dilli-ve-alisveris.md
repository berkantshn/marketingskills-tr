# Çok Dilli AEO ve Yapay Zekâ Alışveriş Yüzeyleri

Çekirdek akışın öngörülebilir biçimde aksadığı iki uzantı: bir dildeki AEO planını başka dillere ve pazarlara taşımak, ve bu yüzeylerin nadiren gösterdiği ürünler için yapay zekâ alışveriş yüzeylerine yatırım yapmak.

## Çok dilli ve çok pazarlı AEO

Sorgunun dili hangi kaynakların gösterildiğini değiştirir. Orijinal paketin aktardığına göre Profound'un yedi model ve 14 ülkede, ana dilde yazılmış istemlerle 3,25 milyar kaynak gösterilmeyi incelediği çalışmada kaynak karışımı ve sosyal kaynak oranları sorgu diline göre belirgin biçimde değişti (Profound, Nisan 2026). İspanyolca pazarlar ülkeler arasında birbirine benziyordu; yani dil bazen coğrafyadan daha belirleyiciydi. Motorlar da ayrıştı: Google AI Overviews çeşitli yerel sosyal kaynaklardan beslenirken ChatGPT'nin sosyal kaynakları Reddit'te yoğunlaştı. Profound yapay zekâ görünürlük takibi satıyor; bunları satıcı araştırması say ve kendi kategorinde doğrula. Çalışmanın Türkiye'yi kapsayıp kapsamadığını orijinal paket belirtmiyor; Türkçe için kendi testini yap.

### Türkiye'den bakınca tipik durumlar

- **Yalnız Türkçe site, Türkiye'ye satış:** Türkçe istemler, Türkiye konumu, Türk kaynakları. İngilizce istem testine gerek yok.
- **Türkçe + İngilizce site (ihracat yapan e-ticaret, yurt dışına satan SaaS, global mobil uygulama):** Türkçe ve İngilizce iki ayrı yapılandırmadır; İngilizce tarafta rakip kümesi, kaynaklar ve fiyat bambaşka olabilir.
- **Aynı dil, farklı ülke:** Türkiye'deki ve Almanya'daki Türkçe konuşan alıcı ayrı yapılandırmalardır (fiyat TL'ye karşı avro, kargo ve iade koşulları farklı).
- Teknik çok dilli SEO (hreflang `tr` / `tr-TR`, dil klasörleri, canonical) için `pazarlama:seo-denetimi` → `references/uluslararasi-seo.md`.

### Kontrol listesi

1. **Dil ile ülkeyi ayrı boyutlar say.** Türkiye'de Türkçe, Almanya'da Türkçe ve Türkiye'de İngilizce üç ayrı yapılandırmadır.
2. **İstemleri ana dildeki talepten kur.** Yerel müşteri araştırması, yerel arama terimleri ve ana dili o dil olan kişiler kullan. İngilizce istem listesini kelime kelime çevirme; kategori adları, birimler ve karar ölçütleri farklıdır (ör. "invoicing software" çevirisi "faturalama yazılımı" değil, Türk alıcının yazdığı "e-fatura programı" veya "ön muhasebe programı"). Türkçe istemlerde ekli varyantları ve karaktersiz yazımı da dene (SKILL.md'deki "Türkçe soru kalıpları").
3. **Her istemi her hedef motorda çalıştır** ve gösterilen kaynakları sınıflandır: sahip olunan, rakip, kazanılmış editoryal, kurumsal, sosyal, pazaryeri veya dizin (sınıflandırma: [kaynak-ve-tavsiye.md](kaynak-ve-tavsiye.md)).
4. **Yerel kaynak pazarını bul.** Hangi yerel yayıncıların, dizinlerin, yorum sitelerinin, toplulukların ve resmî kurumların motor başına tekrar ettiğini not et. Reddit, YouTube, LinkedIn veya küresel bir yayıncının her yerde aynı ağırlıkta olduğunu varsayma; Türkçe sorularda Ekşi Sözlük, Şikayetvar, konu forumları, pazaryeri yorumları ve haber sitelerinin çıkıp çıkmadığına bak.
5. **Yerel bilgileri denetle.** Fiyat ve para birimi (TL, KDV dâhil mi), stok ve kargo, iade ve cayma koşulları, yasal iddialar, destek saatleri, yerel varlıklar (şirket unvanı, adres). Yanlış yerel fiyat kritik bir hatadır ([cevap-dogrulugu.md](cevap-dogrulugu.md)).
6. **Üç açık türünü ayır.** *Çeviri açığı:* sayfa var ama bu dilde yok. *Bilgi açığı:* bilgi yerelde hiçbir yerde yok. *Varlık açığı:* yerel profiller seni tutarsız anlatıyor (ör. Google İşletme Profili'nde eski unvan, pazaryeri mağazasında farklı marka adı).
7. **Yerel kanalları yalnız yerel kaynak karışımı destekliyorsa öner.**
8. **Her yerelleştirilmiş sayfa için ana dili o dil olan bir gözden geçiren ve bir güncellik sorumlusu ata.** Makine çevirisiyle yayımlanmış, gözden geçirilmemiş sayfalar hem okura hem modellere zayıf görünür (Türkçe metin kalitesi için `pazarlama:metin-duzeltme`).
9. **Her dil, ülke ve motoru ayrı raporla**, sonra birleştir.

## Yapay zekâ alışveriş yüzeyleri

Yapay zekâ alışveriş özellikleri (ChatGPT Shopping, Google AI Mode'daki ürün sonuçları, Meta'nın Muse ajanı ve benzerleri) yalnız gerçekten gösterdikleri kategoriler için yatırıma değer. Orijinal paketin aktardığına göre Profound'un testlerinde ChatGPT Shopping'i tetiklemede ürün kategorisi, satın alma niyeti ifadesinden daha güçlüydü: fiziksel tüketici ürünleri onu yazılım, hizmet, seyahat veya finans ürünlerinden çok daha sık tetikledi (Profound, Mart 2026; gözlemsel, OpenAI tetikleme kurallarını yayımlamadı). Bu yüzeylerin Türkiye'de/Türkçe kullanılabilirliği değişebilir; resmî sayfayı kontrol et. Güncel satıcı ve feed şartlarını her platformun kendi belgesinde doğrula.

### Önce uygunluk kontrolü

Herhangi bir denetimden önce teklifi sınıflandır:

| Teklif | Tipik uygunluk |
|---|---|
| Kargoyla gönderilen tüketici ürünü, sarf malzemesi | Güçlü; tam denetle |
| Büyük ekipman veya araç | Dar bir testle başla |
| Yazılım, dijital ürün, hizmet, seyahat, finans ürünü | Genellikle zayıf; emeği sıradan yapay zekâ tavsiyelerine koy |
| Yalnız yerel teklifler | Yerel yüzeylere ve Google İşletme Profili'ne odaklan |

Sonra temsilî istemlerle tekrar tekrar test et. Kartlar ve teklifler çalıştırmadan çalıştırmaya değişir; tek bir ürün dizisi sıralama değildir.

### Veri denetimi (uygunluk gerçekse)

- Tutarlı başlık ve açıklama, marka ve tanımlayıcılar (GTIN/barkod, üretici parça numarası)
- Kategori, özellikler, varyantlar, beden, renk ve uyumluluk
- Görseller
- Fiyat (TRY, KDV dâhil), indirim durumu ve stok; değişikliklerin ne kadar hızlı yayıldığı
- Kargo, iade ve satıcı politikaları
- Gerçek müşterilerden yorum ve puanlar

Satın alan ajanlar ticaret kataloglarından da doğrudan beslenebilir. Orijinal pakete göre Muse, Shopify ürün kataloğunda arama yapıyor; Shopify kullanan bir satıcının katalog verisi denetimin parçasıdır. Türkiye'deki altyapılarda (ikas, Ticimax, IdeaSoft, T-Soft) ürün verisinin hangi feed'lerle dışarı aktarıldığını altyapının güncel belgesinden kontrol et.

**Kaynaklar arasında çelişki ara:** ürün feed'i (Merchant Center), ürün sayfası, yapısal veri (`pazarlama:yapisal-veri`), pazaryeri ürün kartları (Trendyol, Hepsiburada, n11, Amazon.com.tr) ve fiyat karşılaştırma sitelerindeki listeleme. Aynı ürünün bir yerde farklı fiyat, farklı kargo süresi veya farklı adla görünmesi modelin yanlış bilgi aktarmasına yol açar. Editoryal işten önce yanlış veriyi düzelt. Pazaryeri kartları için `pazarlama:pazaryeri-listeleme` (yakında).

Üç sonucu ayrı izle: ürün dâhil edildi mi, öne çıkan satıcı veya teklif sen misin, tüm teklifler arasında görünüyor musun?

Yorum, puan, stok veya indirim asla uydurma. İndirim ve "önceki fiyat" gösterimi kuralları için `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`, yorum kuralları için `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir). Ajan tarafındaki protokoller (Merchant Center, UCP) için SKILL.md'deki ajan deneyimleri bölümüne bak.

---

*Kaynak: Pazar kontrol listesi ve ticaret uygunluk kontrolü, Profound'un MIT lisanslı international-aeo-strategist ve ai-commerce-readiness-auditor skill'lerinden ve Mart-Nisan 2026 çalışmalarından uyarlanmıştır (yeniden ifade edilip düzenlenerek, atıfla).*
