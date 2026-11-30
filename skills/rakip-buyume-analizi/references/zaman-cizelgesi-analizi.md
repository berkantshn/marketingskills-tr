# Eğriyi Neyin Oynattığını Bulmak

7. aşamanın tamamı. Yeni veri gerektirmez, yalnız iki omurga dosyasını kullanır ve `scripts/teardown.mjs moves` ile çalışır. Hangi hamlelerin büyümenin hızlanmasıyla örtüştüğünü gösterir. Hangilerinin buna neden olduğunu gösteremez.

## İçindekiler
- Girdiler
- Betiğin hesapladıkları
- Çıktıyı okumak
- Adı konması gereken karıştırıcı etkenler

---

## Girdiler

**`hamleler.csv`**, tarihli her hamle için bir satır. Sütun adları betiğin okuduğu İngilizce adlardır; `channel` ve `kind` değerleri de aynı listeden seçilir ki İzleme modunda günlükler tutarlı karşılaştırılsın.

| Sütun | Değerler |
|---|---|
| `date` | `YYYY-AA-GG` (yalnız ay biliniyorsa ayın 1'i) |
| `channel` | search, ai, paid, x, youtube, tiktok, instagram, linkedin, reddit, creators, sponsorship, pr, events, product-loop, referral, pricing, lifecycle, sales, infrastructure, hiring, launch; Türkiye'de ek olarak marketplace (pazaryeri), whatsapp, filings (KAP ve Ticaret Sicili Gazetesi) kullanılabilir |
| `kind` | launch, raise, founder-post, creator-video, ad-start, sponsorship, loop-first-seen, page-family, subdomain, tool-added, positioning-change, pricing-change, content-format, review-spike, reported-claim, hire; Türkiye'de ek olarak store-opened (pazaryeri mağazası açıldı), campaign (pazaryeri veya dönem kampanyası) |
| `move` | Tek satır: ne oldu (Türkçe yazılabilir) |
| `reach` | Varsa izlenme, beğeni veya puan |
| `link` | Kanıt adresi |
| `evidence` | `Gözlem` veya `Çıkarım` |

**`trafik.csv`**: `month,visits,brand_searches`; ay başına bir satır, bütün seri için tek sağlayıcıdan. Marka arama hacmi yoksa `brand_searches`'ü boş bırak. Boş hücreler ve eksik aylar sıfır değil boşluk sayılır; iki kez yazılmış bir ay hatadır.

Halka açık bir hedefte KAP'taki çeyreklik gelir bu dosyaya girmez (aylık değil, ziyaret değil). Onu ayrı bir tablo olarak oyun planına koy ve kırılma noktasıyla gözle karşılaştır.

## Betiğin hesapladıkları

```bash
node scripts/teardown.mjs moves --moves hamleler.csv --traffic trafik.csv --out hamleler-ve-buyume.csv
```

- **Büyüme:** ziyaretlerde (ve marka aramalarında) aydan aya yüzde değişim.
- **Kümeler:** bir öncekinden 42 gün içindeki hamle onun kümesine katılır. Pay kümeye bir bütün olarak verilir.
- **Küme başına ivme farkı (lift):** kümenin ayından başlayan üç aydaki ortalama büyüme eksi önceki üç aydaki ortalama, yüzde puan olarak. Ziyaretler ve marka aramaları için ayrı hesaplanır. Altı ayın hepsi gerekir: serinin iki ucuna yakın veya bir boşluğun yanındaki küme kısmi değil, hiç ivme farkı almaz.
- **En iyi kümeler:** ziyaretlerde ivme farkı en büyük üç küme.
- **Öncü kanal:** her kanal için aylık hamle sayısı ile aynı ay, bir ay sonra ve iki ay sonraki büyüme arasında Spearman sıra korelasyonu. 18 aydan az veriyle veya kanalda 6'dan az hamleyle betik "too few to call" (hüküm için çok az) döndürür.

Çıktı JSON'dur: `clusters`, `top` ve `leading`. `--out` kümeleri ayrıca CSV olarak yazar.

## Çıktıyı okumak

- **En iyi kümeler:** her birindeki her hamleyi adıyla say. İvme farkı rakam olarak Gözlemdir. Hamlelerin bunu sürüklediği iddiası Çıkarımdır.
- **Öncü kanal:** etkinliği bir-iki ay sonraki büyümeyle ilişkili bir kanal test edilmeye değer bir ipucudur, bulgu değildir. Aylık veri ve örtüşen hamleler kanıtı zayıflatır.
- **Ziyaretler ve marka aramaları:**
  - Marka aramaları arttı, ziyaretler yatay → hamle talep yarattı ama talep başka bir yoldan geldi (doğrudan, yapay zekâ cevapları, ağızdan ağıza, pazaryeri içi arama).
  - Ziyaretler arttı, marka aramaları yatay → marka dışı arama sayfalarına veya ücretli reklama bak.
  - İkisi de arttı → talep ve yakalama birlikte hareket etti; bir lansmandan veya viral bir andan sonra tipiktir.
- **Yüksek erişim, ivme yok:** çok yayılan ama hiçbir şeyi oynatmayan gönderiler veya kampanyalar. Atlanacak taktikler listesi için iyi adaylardır.
- **Kırılmadan önce ve sonra:** kırılmadan önce başlayan hamleler, sonra başlayanlardan daha güçlü adaylardır; sonrakiler büyümenin sonucu olabilir (daha çok bütçe, daha çok işe alım).
- **Pazaryeri ağırlıklı hedefler:** satışın çoğu pazaryerinden geliyorsa site trafiği büyümeyi eksik gösterir. Pazaryeri değerlendirme sayısının seyrini ayrı bir sayaç olarak eğrinin yanına koy; ikisini aynı seride birleştirme.

## Adı konması gereken karıştırıcı etkenler

İvme farkının raporlandığı her yerde geçerli olanları listele:

- Aynı aylarda bir yatırım turu veya basın dalgası
- Kategori genelinde bir yükseliş (aynı sağlayıcıyla iki benzer şirketin eğrisine bak)
- Mevsimsellik (bir yıl önceki aynı ayla karşılaştır). Türkiye'de özellikle: Efsane Cuma ve 11.11 dönemi, yılbaşı, Ramazan ve Kurban Bayramı (her yıl kayar), okul açılışı, yaz sezonu
- Büyük pazaryeri kampanyaları (hedefin katılıp katılmadığından bağımsız olarak kategori talebini oynatır)
- Ekonomik dalgalanma: kur ve enflasyon sıçramaları talebi ve fiyatları aynı anda oynatabilir
- Bir sağlayıcı tahmin değişikliği (birçok alan adında aynı anda ani sıçrama)
- Alan adı taşıma, yeniden tasarım veya büyük bir site göçü
