# Konumlandırma Varyasyonları Kütüphanesi

Dizin kitleleri farklı çerçevelere tepki verir. Aynı açıklamayı her yere yapıştırma: aynı metin yapay zekâ motorlarına yeni bir sinyal vermez ve her dizin türü farklı bir girişi ödüllendirir.

Bu kütüphaneyle katman başına çeşitler üret. `[ürün]`, `[kategori]`, `[rakipler]`, `[kullanım alanı]` ve `[kitle]` yerine gerçek değerleri koy. Yer tutuculara eklenmiş ekleri (`[ürün]ü`, `[kitle]nin`, `[rakipler]e`) gerçek kelimeye göre ünlü uyumu ve kesme işaretiyle düzelt (ör. "[Ürün]ü" kalıbı, ürün adı Kasa ise "Kasa'yı" olur).

**Dil:** Şablonlar Türkçedir. Global dizinler için İngilizce metni aynı yapıyla, İngilizce okura göre yeniden yaz; Türkçeden kelime kelime çevirme. Türk listeleri için ek notlar: [turkiye-dizinleri.md](turkiye-dizinleri.md) → "Türkçe liste metni".

---

## Çerçeve: giriş cümlesi katmana göre değişir

| Katman | Giriş cümlesi kalıbı | Neden |
|---|---|---|
| Girişim / lansman | "[Ürün], [kitle] için [sonuç] elde etmenin en kolay yolu." | Kurucular önce sonucun netliğine bakar |
| SaaS dizini | "[Ürün], [rakipler] için [farklılaştırıcı] bir alternatif." | "[rakip] alternatifi" arama niyetini yakalar |
| Yapay zekâ dizini | "[Ürün], [sonuç] için [yapay zekâ yeteneği] kullanır." | Bu kitle özellikle yapay zekâ aracı arar |
| Ajan / MCP | "[Ürün], MCP-native / ajan-native bir [kategori]." | Dar ama niyeti yüksek; rakipleri baştan eler |
| Kodsuz | "[Ürün] ile kod yazmadan [çıktı] kurarsın." | Kitle teknik derinlikten çok hızı önemser |
| Geliştirici aracı | "[Ürün], [farklılaştırıcı] özellikli bir [teknik kategori]." | Geliştiriciler özü baştan görmek ister |
| B2B yorum | "[Ürün], [kitle]nin [ölçülebilir iş sonucu] elde etmesine yardım eder." | Yorumcular ve alıcılar getiri dili ister |
| Türk girişim/sektör listesi | "[Ürün], Türkiye'deki [kitle] için [somut sorun]u [nasıl] çözer." | Okur yerel bağlam ve yerel uyum arar |

---

## Şablon: girişim / lansman dizinleri

**Hedef:** Product Hunt, BetaList, Fazier, Uneed, DevHunt, Microlaunch, OpenHunts, LaunchVault, Firsto, PitchWall

**Slogan (10 kelimeden kısa):**
> [Kitle] için [sonuç] elde etmenin [farklılaştırıcı] yolu.

**Kısa açıklama (60 karakter):**
> [Ürün adıyla, sonuç odaklı tek cümle]

**Uzun açıklama (150 kelime):**
> [Ürün], [kitle] için [sonuç] elde etmenin en kolay yolu. [Acı nokta] yaşayan ekipler için yapıldı; [sürtünme]yi [nasıl] ortadan kaldırır.
>
> [Rakip kategorisi]nden farklı olarak [ürün] [farklılaştırıcı 1] ve [farklılaştırıcı 2] sunar. [Eylem 1]i [süre]den kısa sürede yapar, [eylem 2]yi [kısıt] olmadan gerçekleştirir, normalde [maliyet veya teknik beceri] gerektiren [eylem 3]ü kolayca halledersin.
>
> [Ürün]ü [bir cümlelik kuruluş hikâyesi] için kurduk. Bugün [kitle örnekleri] tarafından [kullanım alanı örnekleri] için kullanılıyor.
>
> [Adres] üzerinden ücretsiz dene.

"Kredi kartı gerekmez" gibi ifadeleri yalnız doğruysa kullan.

**Etiketler:** [ürün kategorisi], [kitle türü], [kullanım alanı 1], [kullanım alanı 2], [farklılaştırıcı], [teknoloji]

---

## Şablon: SaaS / yazılım dizinleri

**Hedef:** AlternativeTo, SaaSHub, G2, Capterra, GetApp, SourceForge, Slashdot, Startup Stash, F6S

**Slogan:**
> [Önde gelen rakipler]e [farklılaştırıcı] bir alternatif.

**Uzun açıklama:**
> [Ürün], [rakip 1], [rakip 2] ve [rakip 3]e [farklılaştırıcı] bir alternatif; [rakiplerin karşılamadığı ihtiyaç] olan [kitle] için yapıldı.
>
> [Rakip 1] [kısıt 1], [rakip 2] [kısıt 2] iken [ürün] [çözüm]. [Özellik 1], [özellik 2] ve [özellik 3] tek bir çalışma alanında, [rakiplere göre fiyat konumu] fiyatla.
>
> Öne çıkan özellikler:
> • [Özellik 1] — [fayda]
> • [Özellik 2] — [fayda]
> • [Özellik 3] — [fayda]
> • [Özellik 4] — [fayda]
> • [Entegrasyon 1], [Entegrasyon 2], [Entegrasyon 3] entegrasyonları
>
> [Kitle örnekleri] kullanıyor. [Adres] üzerinden ücretsiz başla.

Rakip hakkındaki her iddia doğru ve kanıtlanabilir olsun; Türkiye'de karşılaştırmalı reklamın şartları vardır (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`; hukuki tavsiye değildir). Karşılaştırma yöntemi: `pazarlama:karsilastirma-sayfalari`.

**Etiketler:** [rakip] alternatifi, [kategori], [kitle], [farklılaştırıcı], [ilk 3 özellik]

---

## Şablon: yapay zekâ dizinleri

**Hedef:** There's An AI For That, Futurepedia, Toolify, Future Tools, aitools.inc, AIStage, LogicBalls, SaasAITools

**Slogan:**
> [Kitle] için yapay zekâ destekli [kategori].

**Uzun açıklama:**
> [Ürün], [temel yapay zekâ yeteneği] sunan yapay zekâ destekli bir [kategori]. [Belirli modeller / teknikler] kullanarak [sonuç] sağlar; böylece [kitle], [yapılacak iş]i çok daha kısa sürede bitirir.
>
> Yapay zekâ temelli olmasını sağlayanlar:
> • [Yapay zekâ özelliği 1] — [ne yaptığı], [model/yaklaşım] ile
> • [Yapay zekâ özelliği 2] — [ne yaptığı]
> • [Yapay zekâ özelliği 3] — [ne yaptığı]
> • [Yapay zekâ özelliği 4] — [ne yaptığı]
>
> [Ürün], [teknoloji yığını] üzerine kurulu ve [modeller/sağlayıcılar]ı destekler. Kullanım alanları: [1], [2], [3], [4].
>
> Ücretsiz kademe var.

**Etiketler:** yapay zekâ [kategori], [yapay zekâ yeteneği 1], [yapay zekâ yeteneği 2], [kitle] için yapay zekâ, [kullanım alanı 1], [kullanım alanı 2], [model sağlayıcı], [farklılaştırıcı]

Ürün kullanıcı verisini yurt dışındaki bir model sağlayıcısına gönderiyorsa Türk müşteri bunu sorabilir; açıklamada nerede işlendiğini dürüstçe söyle (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, yurt dışına aktarım).

---

## Şablon: ajan / MCP kayıtları

**Hedef:** Resmî MCP Registry (`server.json` açıklaması; en fazla 100 karakter), Smithery, Glama, MCP.so, MCP Market, APITracker, AI Agents List, AI Agent Store, AgentHunter

Bu kayıtların çoğu İngilizcedir; metni İngilizce yaz.

**Slogan:**
> Yapay zekâ ajanları için MCP-native [kategori].

**Uzun açıklama:**
> [Ürün], yapay zekâ ajanlarının [yetenek] yapmasını sağlayan MCP-native bir [kategori]. [MCP sunucu yetenekleri]ni Model Context Protocol üzerinden sunar; böylece Claude, ChatGPT, Cursor ve MCP uyumlu her istemcideki ajanlar [eylemler] yapabilir.
>
> MCP yetenekleri:
> • [Araç 1] — [ajanın yapabildiği]
> • [Araç 2] — [ajanın yapabildiği]
> • [Araç 3] — [ajanın yapabildiği]
> • [Kaynak 1] — [sunulan bağlam]
> • [İstem 1] — [hazır istem]
>
> Kimlik doğrulama: [yöntem]. Taşıma: [stdio / Streamable HTTP]. Güvenlik: [güvenlik yaklaşımı].
>
> Kurulum: [tek satırlık kurulum komutu]. Belgeler: [belge adresi].

**Etiketler:** MCP, MCP server, AI agent, agent [kategori], Claude integration, Model Context Protocol, [alan], [kimlik doğrulama türü]

---

## Şablon: kodsuz (no-code) dizinler

**Hedef:** NoCodeFinder, No Code MBA Tools Directory, We Are No Code, NoCode.Tech

**Slogan:**
> Kod yazmadan [çıktı] kur.

**Uzun açıklama:**
> [Ürün] ile kod yazmadan [çıktı] kurarsın. Sürükle bırak veya ne istediğini anlat, gerisini [ürün] halletsin; [teknik kavram 1] ve [teknik kavram 2] kendiliğinden ayarlanır.
>
> Neler kurabilirsin:
> • [Örnek proje 1] — [süre] içinde kuruldu
> • [Örnek proje 2] — [süre] içinde kuruldu
> • [Örnek proje 3] — [süre] içinde kuruldu
>
> Kodsuz kullanıma uygun özellikler:
> • [Görsel özellik 1]
> • [Görsel özellik 2]
> • [Yapay zekâ destekli özellik]
> • [Hazır şablonlar]
>
> Ücretsiz başla. Şablonlar dâhil.

**Etiketler:** no code, kodsuz [kategori], görsel [araç], sürükle bırak, [çıktı türü], [kitle türü]

---

## Şablon: geliştirici / teknik dizinler

**Hedef:** DevHunt, Stackshare, GitHub, Dev.to, Hacker News Show HN

**Slogan:**
> [Teknik farklılaştırıcı] özellikli [teknik kategori].

**Uzun açıklama:**
> [Ürün], [teknoloji yığını] üzerine kurulu bir [teknik kategori]. [Teknik sorun]u [teknik yaklaşım] ile çözer.
>
> Mimari:
> • [Bileşen 1] — [kullanılan teknoloji]
> • [Bileşen 2] — [kullanılan teknoloji]
> • [Bileşen 3] — [kullanılan teknoloji]
>
> Farkı: [teknik içgörü veya yeni yaklaşım]. [Ödünleşim]i [neden] seçtik.
>
> Açık kaynak: [evet/hayır/kısmen]. Kendi sunucunda çalıştırılabilir: [evet/hayır]. Lisans: [lisans].
>
> API: [REST / GraphQL / MCP / gRPC]. SDK'lar: [diller]. Belgeler: [adres].

**Etiketler:** [dil], [çerçeve], [kategori], açık kaynak, API, [teknoloji yığını bileşeni], [mimari yaklaşım]

---

## Şablon: B2B yorum platformları

**Hedef:** G2, Capterra, TrustRadius, GetApp, Crozdesk

**Slogan:**
> [Kitle] için [iş sonucu].

**Uzun açıklama:**
> [Ürün], [kitle]nin [ölçülebilir iş sonucu] elde etmesine yardım eder. Ekipler onu [kullanım alanı 1], [kullanım alanı 2] ve [kullanım alanı 3] için kullanır; [ölçüt]ü [oran] azaltır, [ölçüt]ü [oran] artırır.
>
> Başlıca faydalar:
> • [İş faydası 1] — [nasıl ölçüldüğü]
> • [İş faydası 2] — [nasıl ölçüldüğü]
> • [İş faydası 3] — [nasıl ölçüldüğü]
>
> Entegrasyonlar: [kurumsal entegrasyonlar — HubSpot, Salesforce, Slack vb.]
>
> Güvenlik: [SOC 2 / GDPR / KVKK uyum durumu]. Destek: [destek kademesi]. Fiyat: [fiyat aralığı].
>
> [Müşteri logoları / şirket büyüklüğü] kullanıyor. Vaka çalışmaları: [adres].

Oranları ve müşteri logolarını yalnız ölçtüysen ve izin aldıysan yaz. Müşteri adını veya logosunu kullanmak için izin: `pazarlama:pazarlama-mevzuati` → `references/telif-ve-marka.md` ve `references/kvkk.md`.

**Etiketler:** [iş kullanım alanı], [sektör], [kitle rolü], [uyum], kurumsal [kategori], [entegrasyon 1]

---

## Şablon: Türk girişim ve sektör listeleri

**Hedef:** Startups.watch profili, Egirisim girişim başvurusu, Webrazzi girişim formu, dernek ve teknokent üye listeleri ([turkiye-dizinleri.md](turkiye-dizinleri.md))

**Kısa açıklama (bir cümle):**
> [Ürün], Türkiye'deki [kitle] için [somut sorun]u [nasıl] çözen bir [kategori].

**Uzun açıklama (80-120 kelime):**
> [Ürün], [kitle]nin [iş]ini [nasıl] kolaylaştıran bir [kategori]. [Somut sorun] yaşayan işletmeler için kurduk; [yerel uyum: e-fatura, Türkçe destek, yerel ödeme, verinin tutulduğu yer] baştan var.
>
> [Ölçülmüş bir kanıt: müşteri sayısı, işlem hacmi, şehir sayısı; yalnız doğruysa].
>
> [Kuruluş yılı, ekip büyüklüğü, varsa teknokent veya hızlandırma programı].
>
> [Adres]

Haber değeri taşıyan bir gelişme (yatırım, büyük müşteri, kendi verinden bir bulgu) varsa ayrıca kısa bir haber notu hazırla: `pazarlama:halkla-iliskiler`.

---

## Kategori etiketi kütüphanesi

Her kayıtta ilgili bölümlerden 5-8 etiket seç. Aynı katmandaki iki dizinde birebir aynı etiket setini kullanma. Global dizinlerde İngilizce etiketleri, Türk listelerinde Türkçe karşılıklarını kullan.

### Genel
[kategori], [kitle], [farklılaştırıcı], [kullanım alanı], AI / yapay zekâ, no-code / kodsuz, SaaS, [teknoloji yığını]

### Sektör
B2B, B2C, DTC, e-ticaret, fintek, eğitim teknolojisi, sağlık teknolojisi, pazarlama teknolojisi, geliştirici araçları, verimlilik, içerik üretici araçları, ajans araçları

### Yapılacak iş
lead toplama, lead nitelendirme, müşteri ilk kullanımı (onboarding), ürün önerisi, satış desteği, pazarlama otomasyonu, anket, değerlendirme, hesaplayıcı, test, başvuru formu, e-fatura, ön muhasebe, randevu

### Yapay zekâya özgü
AI agent, LLM, generative AI, conversational AI, RAG, MCP, agent framework, AI form, AI quiz, AI assistant, AI automation

### Teknik
open source, self-hosted, API-first, webhook, Zapier, no-code, low-code, embeddable, white-label, multi-tenant, SSO, SAML

---

## Yap / yapma kısa listesi

**Yap:**
- Giriş cümlesini katmandan katmana değiştir
- Gerçek rakamlar ve belirli farklılaştırıcılar kullan
- Tonu kitleye göre ayarla (geliştiriciye teknik, G2'ye iş dili, Product Hunt'a hevesli ama abartısız)
- Girişim dizinlerinde kurucu veya kuruluş açısını ekle
- Yapay zekâ dizinlerinde yapay zekâ temelli yanla başla
- Türk listelerinde yerel uyumu (e-fatura, Türkçe destek, yerel ödeme) öne çıkar

**Yapma:**
- Aynı 150 kelimelik açıklamayı her yere yapıştırma
- Belirsiz iddialar kullanma ("ışık hızında", "oyunun kurallarını değiştiren", "X'in gücünü keşfedin")
- Her özelliği sayma; katman başına 3-5 özellik seç ve döndür
- Rakip özellikleri hakkında yalan söyleme
- Etiket listesini atlama; moderatörler seni doğru kategoriye etiketlerle yönlendirir
