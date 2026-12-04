# Yıllık tutar güncellemesi ve tetiklenme testleri — Tasarım Belgesi

- **Tarih:** 2026-12-04
- **Durum:** Onaylandı (2026-12-04)
- **Kapsam:** Üç iş: (1) yıllık tutarlara son kullanma işareti ve doğrulayıcı uyarısı, (2) eskiyen tutarları GitHub'da kendiliğinden araştırıp PR açan aylık iş akışı, (3) skill tetiklenme testleri. Ek olarak mali müşavire götürülecek kısa soru listesi.

## 1. Amaç ve neden

Kullanıcı projeyi şimdilik gerçek bir işte kullanmayacak ve hukukçu/mali müşavir incelemesi yaptırmayacak. Bu durumda paketin güvenilirliği, bilgilerin **sessizce eskimemesine** ve **doğru skill'in açılmasına** dayanıyor.

- `pazarlama-mevzuati` referanslarındaki yıllık tutarlar (KVKK cezaları, İYS/6563 cezaları, çekiliş başvuru bedeli, küçük ödül sınırı, tüketici hakem heyeti sınırı vb.) "2026 için" diye yazılı. 1 Ocak 2027'de eskiyecekler ve bunu yakalayan bir mekanizma yok.
- Mevcut aylık kontrol (`.github/workflows/guncellik-kontrolu.yml`) yalnız orijinal İngilizce paketin değişip değişmediğine bakıyor; Türk mevzuatındaki değişiklikleri görmüyor.
- Doğrulayıcı (`scripts/dogrula.py`) 246 "Doğrulama: YYYY-MM-DD" satırına hiç bakmıyor.
- Orijinal paketteki tetiklenme testleri (evals) taşınmadı; 55 skill'in açıklamaları birbirine yakın olabilir.

Kullanıcının isteği: tutarlar zamanı gelince **sistem tarafından kendiliğinden araştırılıp güncellensin**, kullanıcı yalnız sonucu onaylasın.

## 2. Hedefler, hedef olmayanlar, anti-hedefler

**Hedefler**

- Yıllık değişen her tutarın hangi yıl için geçerli olduğu makinece okunabilir olsun.
- Yıl değişince doğrulayıcı eskiyen tutarları ve 12 aydan eski doğrulama tarihlerini **uyarı** olarak listelesin.
- Aylık iş akışı, eskiyen tutar varsa GitHub sunucusunda Claude'u çalıştırsın; Claude resmî kaynaklardan yeni tutarları bulup dosyaları düzenlesin; iş akışı bunları bir PR olarak açsın.
- Tetiklenme testleri: bir cümle listesi ve beklenen skill; elle çalıştırılan bir betik hangi skill'in açıldığını raporlasın.
- Mali müşavire 5-10 soruluk liste.

**Hedef olmayanlar**

- 246 "Doğrulama" satırının her ay otomatik yeniden araştırılması (pahalı, PR'lar gözden geçirilemeyecek kadar büyür). Bunlar yalnız listelenir.
- Tetiklenme testlerinin her push'ta otomatik çalışması (her çalıştırma kullanım harcar).
- Hukukçu inceleme paketi (kullanıcı kararıyla iptal).

**Anti-hedefler**

- **Otomatik merge:** Mevzuat tutarı değiştiren hiçbir PR kendiliğinden merge edilmez.
- **Kaynaksız tutar:** Claude yeni tutarı resmî kaynakla (Resmî Gazete, ilgili kurumun sitesi) gösteremiyorsa o tutarı değiştirmez; "bulunamadı" der.
- **Sessiz başarısızlık:** Araştırma çalışmazsa (site engeli, token hatası) iş akışı PR yerine "elle bakılmalı" issue'su açar.
- **Yıl değişiminde kırılan testler:** Eskiyen tutar hata değil uyarıdır; 1 Ocak'ta `dogrula.py` hâlâ 0 ile çıkar.
- **Secret sızması:** Token yalnız GitHub secret'ında durur; repoda, logda, PR'da görünmez.

## 3. Kısıtlar

- Kullanıcının genel kuralları: branch + PR akışı, main korumalı (doğrudan push yok), commit mesajları İngilizce, Türkçe README/yorum.
- Repo private; GitHub Actions dakikaları private repo kotasından gider (aylık birkaç dakika, sorun değil).
- Kimlik doğrulama: Claude aboneliği (`claude setup-token` ile alınan token, `CLAUDE_CODE_OAUTH_TOKEN` secret'ı). API key de çalışır ama kullanıcıda abonelik var.
- Bazı Türk devlet siteleri yurt dışı sunuculardan gelen otomatik istekleri engelleyebilir (önceki araştırmada Yargıtay sistemi engellemişti).
- Doğrulayıcının yeni kuralları tarihe bağlı olduğu için testlerde "bugün" dışarıdan verilebilmeli.

## 4. Yaklaşımlar

**Otomatik güncelleme nerede çalışsın?** (kullanıcı seçti: 1)

| Yol | Artı | Eksi |
|---|---|---|
| **1. GitHub Actions (seçildi)** | Bilgisayar kapalıyken çalışır; mevcut aylık kontrolle aynı yerde; loglar repoda görünür | Bir kerelik token kurulumu; devlet siteleri GitHub sunucularını engelleyebilir |
| 2. Claude bulut zamanlayıcısı | Repo'da secret yok | Ayar Claude hesabında, repoda görünmez |
| 3. Yarı otomatik (issue + elle oturum) | Kurulum ve ek maliyet yok | Kullanıcının hatırlaması gerekir |

**Actions içinde Claude nasıl çalıştırılsın?** (benim kararım)

- *Resmî `anthropics/claude-code-action@v1`:* Claude GitHub uygulamasının repoya kurulmasını istiyor; belgelerine göre PR'ı kendisi açmıyor, "PR oluştur" bağlantısı veriyor.
- *Claude Code CLI'yi doğrudan çalıştırmak (seçildi):* `npm i -g @anthropic-ai/claude-code` ve `claude -p` ile, `CLAUDE_CODE_OAUTH_TOKEN` ortam değişkeniyle. Claude yalnız dosya okur/düzenler ve web'de araştırır; git'e dokunmaz. Branch, commit, test ve PR'ı iş akışının kendi adımları yapar. GitHub uygulaması gerekmez, ne olacağı tamamen iş akışında yazılıdır.

**Tutarlar nasıl işaretlensin?** (benim kararım)

- *Metindeki "2026 için" ifadesini aramak:* farklı yazılmış tutarları kaçırır, yanlış eşleşme üretir.
- *Görünmez HTML yorumu `<!-- yillik: 2026 -->` (seçildi):* tutarın bulunduğu satıra eklenir, Markdown'da görünmez, makinece kesin okunur.

## 5. Tasarım

### 5.1 Yıllık işaret

- Biçim: `<!-- yillik: YYYY -->`, tutarın geçtiği satırın sonuna. Bir satırda birden çok tutar varsa tek işaret yeter.
- Kapsam: `skills/` altındaki tüm `.md` dosyaları. Bugün yıllık tutarlar `pazarlama-mevzuati/references/` altındaki dört dosyada (cekilis-ve-kampanya, iys-ticari-ileti, tuketici-ve-abonelik, teyit-gerekenler) ve kvkk.md ile pazaryeri-ve-vergi.md'deki tablolarda; uygulama sırasında tüm skill'ler TL tutarı ve "2026" için taranır.
- Tablo satırlarında işaret satır sonuna konur (tabloyu bozmaz).

### 5.2 Doğrulayıcı (`scripts/dogrula.py`)

- Yeni kural **eskiyen yıllık tutar**: işaretteki yıl < bugünün yılı → `UYARI ... yıllık tutar YYYY için; güncellenmeli`.
- Yeni kural **eski doğrulama**: `Doğrulama: YYYY-MM-DD` tarihi bugünden 365 günden eski → `UYARI`.
- İkisi de uyarıdır, çıkış kodunu değiştirmez.
- `--bugun YYYY-MM-DD` seçeneği (testler ve elle deneme için; varsayılan bugünün tarihi).
- `--eskiyenler-json` seçeneği: yalnız eskiyen yıllık tutarları JSON olarak yazar (dosya, satır, yıl, satır metni). İş akışı bunu kullanır.
- Testler: `tests/test_dogrula.py`'ye iki kuralın eskimiş / güncel / bozuk işaret durumları ve `--bugun` ile yıl sınırı.

### 5.3 Aylık iş akışına "yıllık güncelleme" işi

Mevcut `guncellik-kontrolu.yml`'ye ayrı bir job (`yillik-tutarlar`) eklenir; aynı takvimle (her ayın 1'i) ve elle çalışır.

1. `python scripts/dogrula.py --eskiyenler-json > eskiyenler.json`. Liste boşsa iş biter.
2. Aynı ay için açık bir yıllık güncelleme PR'ı veya issue'su varsa iş biter (tekrar açmaz).
3. Token secret'ı tanımlı değilse: "Yıllık tutarlar eskidi, token kurulmadığı için otomatik güncelleme yapılmadı" issue'su açar ve biter.
4. Claude Code kurulur; `claude -p` şu talimatla çalışır (talimat repoda `scripts/yillik_guncelleme_talimati.md` dosyasında durur):
   - eskiyenler.json'daki her tutar için yeni yılın resmî tutarını bul (Resmî Gazete, ilgili kurumun duyurusu, yeniden değerleme oranı tebliği);
   - bulduğunu kaynak adresiyle ve "Doğrulama: <bugün>" satırıyla yaz, işaretin yılını güncelle;
   - resmî kaynakta bulamadığın tutara dokunma;
   - sonuçları `guncelleme-raporu.md`'ye yaz (madde başına: eski değer, yeni değer, kaynak, ya da "bulunamadı — neden").
   - İzinli araçlar: Read, Edit, Glob, Grep, WebSearch, WebFetch. Bash ve git yok.
5. İkinci bir `claude -p` çağrısı **bağımsız doğrulama** yapar: yalnız değişen satırları ve rapordaki kaynakları açıp her yeni tutarın kaynakta gerçekten yazdığını kontrol eder; tutmayanı rapora "doğrulanamadı" diye işler ve o değişikliği geri alır.
6. `python scripts/dogrula.py` ve `python -m unittest discover -s tests` çalışır; hata varsa PR açılmaz, issue açılır.
7. Değişiklik varsa: `chore/yillik-tutarlar-YYYY-MM` branch'i, conventional commit (`docs(pazarlama-mevzuati): update YYYY annual amounts`), push, `gh pr create` (başlık İngilizce, açıklama Türkçe; gövde = guncelleme-raporu.md). Değişiklik yoksa ve bulunamayanlar varsa issue açar.
8. Bulunamayan tutarlar işaretli kalmaya devam ettiği için sonraki ay iş akışı yeniden dener (KVKK ve Milli Piyango tutarları Ocak ortasına kadar yayımlanmayabilir).

Gerekli izinler: `contents: write`, `pull-requests: write`, `issues: write`. Repo ayarı "Allow GitHub Actions to create and approve pull requests" açılmalı. Main koruması değişmez; iş akışı yalnız yeni branch'e push eder.

Kurulum (kullanıcıyla birlikte, bir kez): `claude setup-token` → çıkan token GitHub'da `CLAUDE_CODE_OAUTH_TOKEN` secret'ı olarak kaydedilir (`gh secret set`, değer ekrana yazılmaz). Token'ın süresi dolarsa 3. adımdaki gibi issue açılır.

Deneme: iş akışı `workflow_dispatch` ile ve test amaçlı bir girdiyle (`bugun: 2027-01-15`) elle çalıştırılabilir; böylece 2026 tutarlarıyla Ocak'ı beklemeden uçtan uca denenir. Bu denemede Claude 2027 tutarlarını bulamayacağı için beklenen sonuç "bulunamadı" issue'sudur; asıl araştırma akışı bir tutarı geçici olarak eski yıla işaretleyerek (ör. 2025 tutarı) denenebilir.

### 5.4 Tetiklenme testleri

- `evals/tetiklenme.json`: `{ "cumle": "...", "beklenen": ["skill-adi", ...] }` listesi (birden çok kabul edilebilir skill olabilir). Başlangıç: 55 skill'in her biri için en az bir cümle; README'deki deneme cümleleri ve skill'siz/skill'li karşılaştırmanın 25 sorusu kaynak.
- `scripts/tetiklenme_testi.py`: her cümleyi `claude -p --plugin-dir <repo> --output-format stream-json` ile çalıştırır; akıştaki **ilk Skill çağrısını** görünce süreci durdurur (cevabın tamamını üretmez, maliyet düşük kalır). Sonuç: cümle, beklenen, açılan, geçti/kaldı. Özet: X/Y geçti, karışan skill çiftleri.
- Seçenekler: `--model` (varsayılan kullanıcının varsayılanı), `--paralel N`, `--sadece <skill>`.
- Elle çalıştırılır; README "Bakım" bölümüne ne zaman çalıştırılacağı yazılır (skill açıklaması değiştiğinde, orijinal paketten güncelleme alındığında).
- Betiğin kendi mantığı (akış ayrıştırma, sonuç karşılaştırma) `tests/` altında Claude çağırmadan, örnek akış dosyalarıyla test edilir.

### 5.5 Mali müşavir soruları

- `docs/mali-musavir-sorulari.md`: `teyit-gerekenler.md`'deki açık/kısmen çözülmüş vergi ve muhasebe maddelerinden (pazaryeri stopajı, çekiliş ikramiye vergisi, influencer ödemelerinin vergilendirilmesi, e-Fatura/e-Arşiv eşiği, yurt dışı reklam hizmeti KDV'si gibi) en önemli 5-10'u; her soru tek paragraf, repo'daki mevcut cevabıyla birlikte ("biz şöyle yazdık, doğru mu?"). Hukuk soruları dahil edilmez.

### 5.6 Gözden geçirme sonrası netleşenler

Bağımsız gözden geçirme altı nokta sordu; kararlar (aksi belirtilmedikçe benim kararım, kullanıcı itiraz edebilir):

1. **Açık PR varken:** Herhangi bir açık yıllık güncelleme PR'ı varsa (hangi ay açılmış olursa olsun) iş akışı yeni araştırma yapmaz; yalnız log'a "önce açık PR merge edilmeli" yazar. Aynı içerikte iki çakışan PR oluşmaz. Bulunamayan tutarlar için yeniden deneme, PR merge edildikten sonraki ilk ayda olur.
2. **Doğrulama tarihi:** Bot, bölümün ortak `Doğrulama:` satırını değiştirmez (o satır bütün bölümün yeniden kontrol edildiği anlamına gelir). Bunun yerine güncellediği tutarın hemen ardına kısa bir not yazar: `(YYYY tutarı; kaynak: <adres>; doğrulama: YYYY-MM-DD)`. 365 gün kuralı yalnız `Doğrulama:` satırlarına bakar.
3. **Tetiklenme testinin ortamı:** Betik Claude'u `--setting-sources project` ile ve boş bir geçici klasörde başlatır (karşılaştırma denemesinde bu ayarla yalnız bu plugin yüklendiği, kullanıcının diğer plugin'lerinin yüklenmediği görüldü). Ek güvence olarak `pazarlama:` ile başlamayan Skill çağrıları yok sayılır; ilk `pazarlama:` çağrısında veya en fazla 3 turda süreç durdurulur.
4. **Sürüm ve CHANGELOG:** Değişiklik varsa iş akışı kendi adımında (betikle, Claude değil) `pazarlama-mevzuati/SKILL.md`'deki `metadata.version`'ın yama numarasını artırır ve `CHANGELOG.md` `[Unreleased]` bölümüne bir madde ekler.
5. **Deneme modu:** Elle çalıştırmada `deneme: true` girdisi her şeyi yapar ama push/PR/issue yapmaz; rapor ve değişiklik farkı (diff) iş akışının indirilebilir çıktısı (artifact) olarak kalır. `bugun` girdisi yalnız deneme modunda kabul edilir. Talimat, Claude'a yalnız yürürlüğe girmiş yılın tutarını yazmasını söyler.
6. **Commit kimliği ve secret taraması:** Bot commit'leri `github-actions[bot]` kimliğiyle atılır (kullanıcının adıyla atmak, kullanıcının yapmadığı bir commit'i ona mal eder). Commit'ten önce iş akışı resmî gitleaks programını indirip değişen dosyaları tarar; bulgu varsa commit atmaz, issue açar. *(Kullanıcı onayladı.)*
7. **Karşılaştırma soruları:** 25 soru şu an oturumun geçici klasöründe; tetiklenme listesine (beklenen skill'leriyle) `evals/tetiklenme.json` içinde taşınır.

## 6. Uygulayıcıya bırakılanlar

- Hangi satırların yıllık tutar sayılacağı (tarama sırasında belirlenir; şüpheli olanlar listelenip kullanıcıya gösterilir).
- Claude talimat metninin ayrıntısı, `--max-turns` değeri, model seçimi (varsayılan model).
- Tetiklenme cümlelerinin tam listesi.
- Mali müşavir sorularının seçimi (5-10 arası).

## 7. Sıralama

Ayrı branch ve PR'lar: (a) işaret + doğrulayıcı kuralları, (b) aylık iş akışı + talimat + kurulum, (c) tetiklenme testleri, (d) mali müşavir soruları. (b), (a)'ya bağlıdır.
