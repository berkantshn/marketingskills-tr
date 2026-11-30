# Yapay Zekânın Kaynak Gösterdiği LinkedIn İçeriği

Orijinal paketin aktardığı çalışmalara göre LinkedIn, profesyonel ve B2B sorularda en çok kaynak gösterilen alan adlarından biri. Ama LinkedIn'in hangi yüzeyinin kaynak gösterildiği motora göre çok değişiyor ve bu karışım 2026'da sert biçimde kaydı. Buradaki her rakamı tarihli bir anlık görüntü say ve kendi istemlerinle kontrol et.

**Türkiye'den bakınca:** Türkiye'de LinkedIn ağırlıkla B2B, işe alım ve profesyonel hizmetler için önemlidir; tüketici markalarında (e-ticaret, mobil uygulama) önceliği kendi istem testine göre belirle. Aşağıdaki çalışmaların hepsi İngilizce sorgularla ve çoğunlukla ABD ağırlıklı örneklemlerle yapıldı; Türkçe sorularda LinkedIn'in ne kadar kaynak gösterildiğine dair doğrulanmış veri yok.

## İçindekiler
- Hangi yüzey, hangi motor
- Kim neyi tarayabiliyor
- LinkedIn içeriğini kaynak gösterilebilir yapan şeyler
- Kalıcılık
- Riskler
- Kontrol listesi
- Kaynaklar

---

## Hangi yüzey, hangi motor

| Motor | LinkedIn'den neyi kaynak gösteriyor (2026, orijinal pakete göre) |
|---|---|
| **ChatGPT** | Pulse makalelerinden akış gönderilerine kaydı. Ahrefs verisine göre Mayıs-Ekim 2026 arasında ChatGPT'nin `/pulse/` kaynak gösterilmeleri ~%86 düştü, `/posts/` kaynak gösterilmeleri ~%74 arttı; Reddit'i de vuran Ağustos ortası getirme değişikliğinde LinkedIn genelinde ~%36 düşüş oldu |
| **Perplexity** | OtterlyAI'ın örnekleminde ve orijinal paketin Ahrefs çekiminde en yüksek ham LinkedIn kaynak gösterilme sayısı; Ahrefs'te en büyük pay şirket sayfalarında. (Semrush, LinkedIn'i hiç kaynak gösteren cevapların oranını ölçtüğünde Perplexity'de bunu ChatGPT'den ve AI Mode'dan düşük buldu; sıralama ölçüte bağlı) |
| **Copilot** | LinkedIn'i yoğun ve artan biçimde kaynak gösteriyor (Mayıs → Ekim 2026'da iki katından fazla, Reddit kaynak gösterilmelerinin ~6,5 katı). Pulse ve gönderiler birlikte görünüyor |
| **Google AI Overviews / AI Mode** | Gönderiler ve Pulse birlikte, ayrıca şirket sayfaları |
| **Gemini** | LinkedIn'i neredeyse hiç kaynak göstermiyor (üç ayrı veri setinde ~0). Gemini görünürlüğü için LinkedIn'e güvenme |
| **Claude** | Arama tarayıcısı makalelere, gönderilere, profillere ve şirket sayfalarına açık (aşağıda); yayımlanmış kaynak gösterilme verisi az |

**Bunun anlamı:**
- İkisini de yayımla: ChatGPT için akış gönderileri; Perplexity, Copilot ve Google'ın yapay zekâ özellikleri için uzun makaleler.
- Kişilerin profilleri kadar şirket sayfasını da güncel tut. Perplexity en çok şirket sayfalarını, ChatGPT ve AI Mode çoğunlukla bireysel üyeleri kaynak gösteriyor.
- Ortak makaleleri (`/advice/`) atla. Orijinal pakete göre bunlar artık fiilen kaynak gösterilmiyor.

**Orijinal paketin Ahrefs anlık görüntüsü** (Ahrefs'in yapay zekâ cevapları verisinde linkedin.com adreslerinin kaynak gösterilmeleri, 2026-10-02'de çekildi; istem havuzu zamanla değiştiği için yalnız yön göstergesi say):

| Yol | ChatGPT, 1 Mayıs | ChatGPT, Ekim | Perplexity | AI Overviews | AI Mode | Copilot | Gemini |
|---|---|---|---|---|---|---|---|
| Tüm linkedin.com | 239 bin | 185 bin | 787 bin | 352 bin | 292 bin | 154 bin (Mayıs'ta 65 bin) | ~0,7 bin |
| `/pulse/` makaleleri | 22,7 bin | 3,3 bin | 84 bin | 43 bin | 51 bin | 23 bin | ~0 |
| `/posts/` | 17,7 bin | 30,8 bin | 133 bin | 62 bin | 55 bin | 18 bin | 0 |
| `/company/` | — | — | 474 bin | 51 bin | 41 bin | 15 bin | — |
| `/in/` profilleri | — | — | 103 bin | 12 bin | 13 bin | 15 bin | — |

---

## Kim neyi tarayabiliyor

LinkedIn'in [robots.txt dosyası](https://www.linkedin.com/robots.txt) (2026-11-30'da kontrol edildi; dosya sık değişebilir, kendin yeniden aç):

| Tarayıcı | Makaleler (`/pulse/`), gönderiler (`/posts/`), profiller (`/in/`), şirket sayfaları (`/company/`) |
|---|---|
| Googlebot, Bingbot | Kendi adlı gruplarında bu yollar engellenmemiş |
| OAI-SearchBot (ChatGPT araması), Claude-SearchBot | Kendi adlı gruplarında bu yollar engellenmemiş |
| GPTBot, ChatGPT-User, ClaudeBot, Claude-User, PerplexityBot, Perplexity-User, Google-Extended, CCBot | Adlı gruplarında `Disallow: /` (tümü engelli) |
| Adı geçmeyen diğer botlar (`User-agent: *`) | `Disallow: /` (tümü engelli) |

Yani ChatGPT ve Claude LinkedIn'i arama dizinlerinden kaynak gösterebilir, ama kullanıcının "şu sayfayı oku" dediği canlı okuyucuları sayfayı açamaz. Perplexity'nin iki botu da engelli olduğu hâlde orijinal pakete göre LinkedIn'i en çok o kaynak gösteriyor; muhtemelen başka bir dizin üzerinden.

**Kendi makalelerinde `noindex` var mı bak.** Orijinal paketin aktardığına göre LinkedIn bazı Pulse makalelerini, söylendiğine göre takipçisi veya etkileşimi düşük hesaplardan, yalnız tarayıcılar için `noindex` yapıyor gibi görünüyor; giriş yapmış yazar bunu hiç görmüyor (tek bir küçük test, n=3). Önemsediğin her tarayıcı için hem robots meta etiketini hem de son cevaptaki `X-Robots-Tag` başlığını kontrol et:

```bash
URL=https://www.linkedin.com/pulse/makale-adresin
for UA in Googlebot bingbot OAI-SearchBot; do
  echo "== $UA"
  curl -sIL -A "$UA" "$URL" | grep -iE '^(HTTP/|x-robots-tag)'
  curl -sL -A "$UA" "$URL" | grep -ioE '<meta[^>]+name="(robots|googlebot|bingbot)"[^>]*>'
done
```

Bir tarayıcı için iki yerden birinde `noindex` görmek, o motorun dizininin makaleyi büyük olasılıkla taşımayacağı demektir. Etiketin olmaması dizine girdiğinin kanıtı değildir; `site:` aramasıyla doğrula.

---

## LinkedIn içeriğini kaynak gösterilebilir yapan şeyler

**Bağımsız verilerin desteklediği (orijinal paketin aktardığına göre):**
- **Etkileşimin etkisi neredeyse yok.** Beğeni ve yorumların kaynak gösterilmeyle ilişkisi çok zayıf. Kaynak gösterilen gönderilerin ortancası 15-25 tepki alıyor; 100 tepkili gönderi 10.000 tepkili kadar sık kaynak gösteriliyor.
- **Takipçi sayısının etkisi az.** 500'den az takipçili yazarlar da kaynak gösteriliyor; kaynak gösterilmelerin yaklaşık yarısı 10 binden az takipçili yazarlardan.
- **Yeniden paylaşım değil özgün içerik.** Kaynak gösterilen gönderilerin yaklaşık %95'i özgün.
- **Bir şey öğret.** Kaynak gösterilen gönderilerin çoğu bilgi veya tavsiye paylaşıyor.
- **Süreklilik.** Kaynak gösterilen gönderi yazarlarının yaklaşık %75'i önceki dört haftada 5 veya daha fazla paylaşım yapmış.
- **Uzunluk.** Kaynak gösterilen makaleler çoğunlukla 500-2.000 kelime, gönderiler çoğunlukla 50-300 kelime. (İngilizce ölçüm; Türkçe eklemeli bir dil olduğu için aynı içerik daha az kelimeyle yazılır, kelime sayısını katı sınır sayma.)
- **Yakın tarihli.** Kaynak gösterilen içeriğin yaklaşık yarısı üç aydan yeni.

**Satıcının nedensellik modeli (Scrunch, ~4 bin gönderi, yön göstergesi say):** Teknik ayrıntı (+%77), araç, şirket ve kişi gibi adı geçen varlıklar (+%33) ve niş bir konu (+%18) kaynak gösterilmeyi artırdı. Unicode kalın veya italik metin (−%58) ve "bağlantı yorumlarda" (−%31) gönderinin kendi kaynak gösterilmesini düşürdü. Çalışma ChatGPT hakkında; ayrıca bağlantıyı yoruma koymanın bağlantı verilen sayfanın kaynak gösterilmesine yardım edebildiğini de buldu. Hedefin kendi sitene kaynak gösterilme kazanmaksa bu bir ödünleşimdir.

**Platformun söylediği (orijinal pakete göre LinkedIn'in AEO rehberi, Mart 2026):** 800-1.200 kelimelik makaleler, 200-300 kelimelik gönderiler, haftada 2-3 paylaşım. Rehber ayrıca 3.000'i aşkın takipçinin ve 10'u aşkın yorumun yardım ettiğini söylüyor; yukarıdaki bağımsız veriler bunu desteklemiyor.

**İşleyiş:**
- Orijinal pakete göre bir gönderinin ilk kelimeleri adresinin (slug) parçası olur; hedef ifadeyi başa koy. Türkçe karakterlerin adreste nasıl göründüğünü kendi gönderinde kontrol et.
- Makaleleri blog içeriği gibi kur: açık ara başlıklar, erkenden doğrudan cevap, somut rakamlar ve adlar.
- Türkçe yaz ama Türk alıcının soruda kullandığı terimleri kullan; sektörde İngilizce terim yerleşmişse (ör. "churn", "lead") ilk geçtiği yerde Türkçesini de ver.

---

## Kalıcılık

- Belirli ve rekabeti düşük istemlerde kaynak gösterilmeler kalıcı olabilir. Orijinal paketin aktardığı bir anekdotta bir B2B yazarının altı Pulse makalesi, niş bir istem için ~20 hafta boyunca izlenen 28 çalıştırmanın %54-86'sında kaynak gösterildi (Eylül 2026).
- Platform düzeyinde ise oynaktırlar. Orijinal pakete göre sabit istemli bir çalışma LinkedIn'in yapay zekâ cevaplarındaki payının Şubat-Temmuz 2026 arasında ~%65 düştüğünü ölçerken, başkaları aynı aylarda Perplexity'de arttığını ölçtü. Motor bazında izle ve tüm üçüncü taraf emeğini LinkedIn'e koyma (bkz. [ajan-hazirligi.md](ajan-hazirligi.md) içindeki kaynak oynaklığı bölümü).

---

## Riskler

- **Kanonik kontrolü yok.** Orijinal pakete göre LinkedIn makalelerde kanonik adresi kendisi belirliyor; blog yazının tam bir kopyası kendi sayfanla yarışır. Önce kendi sitende yayımla, sonra uyarlanmış bir sürüm (anlamlı bir kısmını yeniden yaz) veya kendi sayfana bağlantı veren bir özet paylaş.
- **Sahibi sen değilsin.** Dizine almayı LinkedIn belirler, makaleleri `noindex` yapabilir, biçimleri değiştirir. Üye içeriğinin yapay zekâ modeli eğitiminde kullanılmasıyla ilgili ayarlar ve varsayılanlar bölgeye göre değişebilir; hesabının veri gizliliği ayarlarını ve LinkedIn'in güncel yardım sayfasını kontrol et. Kişisel veri tarafı için `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (hukuki tavsiye değildir).
- **Gemini kör noktası.** LinkedIn üzerine kurulan görünürlük Gemini'ye taşınmaz.

---

## Kontrol listesi

- [ ] Hem akış gönderileri hem uzun makaleler var, önemsediğin motorlara göre dengelenmiş
- [ ] Şirket sayfası eksiksiz ve Hakkımızda sayfanla tutarlı (bkz. [konumlandirma-ve-ortak-soylem.md](konumlandirma-ve-ortak-soylem.md))
- [ ] Hedef ifade gönderinin ilk kelimelerinde
- [ ] Özgün, belirli, teknik içerik ve adı geçen varlıklar; Unicode kalın yok; bağlantının nereye gideceğine bilinçli karar verildi (gönderide olursa gönderiye, yorumda olursa hedef sayfaya yardım edebilir)
- [ ] Makaleler tarayıcıya özel `noindex` için kontrol edildi
- [ ] Blog yazıları önce kendi sitende yayımlandı; LinkedIn sürümü kopya değil, uyarlama
- [ ] Kaynak gösterilmeler motor bazında izleniyor, ayda bir yeniden kontrol ediliyor; Türkçe ve İngilizce istemler ayrı

---

## Kaynaklar

Orijinal paketin aktardığı kaynaklar (İngilizce). Hepsi tarihli; çoğu kendi izleme aracını çalıştıran satıcıların çalışması, hiçbiri tamamen tarafsız değil.

- Profound, LinkedIn'in profesyonel sorgularda en çok kaynak gösterilen alan adı olması (Mart 2026): https://www.tryprofound.com/blog/linkedin-is-the-most-cited-domain-for-professional-queries-in-ai-search
- Semrush, LinkedIn yapay zekâ görünürlüğü çalışması, 325 bin istem (Mart 2026): https://www.semrush.com/blog/linkedin-ai-visibility-study/
- OtterlyAI, LinkedIn yapay zekâ araması kaynak gösterilme çalışması, 1,31 milyon kaynak gösterilme (Haziran 2026): https://otterly.ai/blog/linkedin-ai-search-citations-study/
- Cloro, LinkedIn makaleleri ve gönderileri (Ağustos-Eylül 2026): https://cloro.dev/blog/linkedin-articles-vs-posts/
- Goodie, sosyal medyanın yapay zekâda kaynak gösterilmesi çalışması (Eylül 2026): https://higoodie.com/blog/social-media-ai-citations-study-2026/
- Scrunch, LinkedIn gönderileri ve ChatGPT kaynak gösterilmeleri (Mayıs 2026): https://scrunch.com/blog/linkedin-posts-robots-cant-resist-what-data-says-about-chatgpt-citations
- Ağustos 2026 ortası ChatGPT kaynak kayması (Promptwatch, Petra Labs): https://somethinginc.com/blog/chatgpt-citation-sources-docs-replaced-reddit/
- Ahrefs yapay zekâ cevapları verisi, adres yoluna göre, 2026-10-02'de çekildi (yön göstergesi; istem havuzu zamanla değişir)
- LinkedIn robots.txt (orijinal pakette 2026-10-02'de, bu uyarlamada 2026-11-30'da kontrol edildi); LinkedIn'in AEO rehberi (Mart 2026)
