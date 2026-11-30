# Ajan Kayıt Dosyaları

Ürün bir MCP sunucusu, bir kodlama ajanı eklentisi veya bir ajan skill'i yayımlıyorsa, herkese açık deposundaki birkaç dosya ajanların ve kullanıcılarının onu nerede bulacağını belirler. Bazı kayıtlar dosya var olduğu anda depoyu listeler; çoğu yine de bir sahiplenme veya başvuru adımı ister. Önce dosyaları ekle, sonra [dizin-listesi.md](dizin-listesi.md) → Katman 4'teki elle yapılan adımları uygula.

Orijinal paket bu tabloyu her kaydın kendi belgesine göre 2026-11-11'de kontrol etmiş. Bu uyarlamada resmî MCP Registry ve Claude Code satırları 2026-12-01'de ayrıca doğrulandı; diğerleri orijinal pakete göredir. Bu bilgiler sık değişir; bir ayrıntıya güvenmeden önce bağlantılı belgeyi yeniden kontrol et.

| Dosya | Kayıt | Listeleme | Ne yapılır |
|---|---|---|---|
| `server.json` | Resmî MCP Registry | Elle yayımlama | `mcp-publisher publish` ([dizin-listesi.md](dizin-listesi.md), Katman 4A). `description` en fazla 100 karakter; liste kitindeki `summary_100`'ü kullan ([hızlı başlangıç](https://modelcontextprotocol.io/registry/quickstart), 2026-12-01'de açıldı) |
| `glama.json` | Glama | Elle sahiplenme | Kökte `"$schema": "https://glama.ai/mcp/schemas/server.json"` ve `"maintainers": ["github-kullanici-adin"]` içeren dosya. Kuruluşa ait depolar için zorunlu; kişisel depolar GitHub ile giriş yaparak sahiplenebilir. Değiştirdikten sonra sahiplenmeyi yeniden çalıştır (orijinal pakete göre) |
| `gemini-extension.json` | Gemini CLI eklenti galerisi | Otomatik | Herkese açık depo, dosya depo kökünde (veya sürüm arşivinin kökünde) ve `gemini-cli-extension` GitHub konusu. Galeri etiketli depoları günlük tarar (orijinal pakete göre) |
| `.cursor-plugin/plugin.json` | Cursor Marketplace | Başvuru ve inceleme | cursor.com/marketplace/publish adresinden başvur; her eklenti elle incelenir (orijinal pakete göre) |
| `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` | Claude Code | Kendi pazar yerin; dizin ayrı başvuruyla | `marketplace.json` depoya girdiği anda eklenti yayımlanmış olur, başvuru formu yoktur; kullanıcılar `claude plugin marketplace add sahip/depo` ve `claude plugin install <ad>@<pazar-yeri>` ile kurar. Anthropic'in dizini (claude.ai, Cowork ve Claude Code) ayrı ve incelemeli bir başvurudur; ücretli bir claude.ai planı ve GitHub deposu ister ([eklenti yayımlama](https://code.claude.com/docs/en/plugins/publish.md), 2026-12-01'de açıldı) |
| `SKILL.md` | skills.sh | Kurulumlardan otomatik | İnsanlar `npx skills add sahip/depo` çalıştırdıkça skill'ler anonim kurulum verisiyle sıralamada görünür. Başvuru adımı ve listeleyen bir dosya yoktur (orijinal pakete göre) |
| `SKILL.md` | ClawHub | Elle yayımlama | `clawhub skill publish <yol>`. Önce [dizin-listesi.md](dizin-listesi.md) → Katman 4E'deki güvenlik uyarısını oku |
| depo adresi | MCP Market | Başvuru ve inceleme | GitHub deposunu gönder; ücretsiz sıra haftalar sürer, ücretli hızlı geçiş daha kısadır (orijinal pakete göre) |

## Resmî MCP Registry neleri besler

Kaydın belgesi, kaydın öncelikle aşağı akıştaki toplayıcıların ve MCP pazar yerlerinin okuması için tasarlandığını ve toplayıcıların API'den düzenli aralıklarla veri çekmesinin beklendiğini söyler ([MCP Registry hakkında](https://modelcontextprotocol.io/registry/about), 2026-12-01'de açıldı). Yani önce burada yayımlamak ayrı başvuruları azaltabilir. Yine de her birini varsayma, kontrol et:

- **PulseMCP:** Orijinal pakete göre kayıttaki sunucuları otomatik alıyor, ama kontrol edildiğinde dizini duraklatılmıştı.
- **GitHub MCP Registry** (github.com/mcp): Orijinal pakete göre kayıttaki sunucuları otomatik göstereceği duyurulmuştu. Başka bir adımı atlamadan önce sunucunun orada göründüğünü doğrula.

## Yayımlamadan önce kontroller

- Her manifesto liste kitiyle aynı görünen adı, açıklamayı ve adresi kullanır. Kayıt kimlikleri ayrıdır: `server.json` içindeki `name`, marka adı değil `io.github.kullanici/sunucu` gibi ad alanlı bir kimliktir.
- Açıklamalar her sınıra tam sığar. Kayıtlar sınırı aşan bir alanı yayımlama anında reddeder.
- GitHub deposunu dizine ekleyen kayıtlar için (Glama, Gemini galerisi, MCP Market, eklenti pazar yerleri) depo herkese açıktır, bir lisans dosyası ve ne yaptığını ve nasıl kurulduğunu anlatan bir README vardır. Kaynağı kapalı bir uzak MCP sunucusu da yalnız uç nokta meta verisiyle resmî MCP Registry'de yayımlanabilir; sunucunun herkese açık erişilebilir olması gerekir.
- Yayımladığın sürüm için manifestolardaki sürümler (`package.json`, `server.json`, eklenti manifestoları) birbirini tutar. Orijinal pakete göre resmî MCP Registry'de yayımlanan sürüm sonradan değiştirilemez.

## Kaynaklar (İngilizce)

- [Resmî MCP Registry server.json şeması](https://github.com/modelcontextprotocol/registry/blob/main/docs/reference/server-json/draft/server.schema.json), [kayıt hakkında](https://modelcontextprotocol.io/registry/about) ve [hızlı başlangıç](https://modelcontextprotocol.io/registry/quickstart)
- [glama.json nedir](https://glama.ai/blog/2025-07-08-what-is-glamajson)
- [Gemini CLI eklentilerini yayımlama](https://geminicli.com/docs/extensions/releasing/)
- [Cursor eklentileri](https://cursor.com/docs/plugins)
- [Claude Code eklentilerini yayımlama](https://code.claude.com/docs/en/plugins/publish.md)
- [skills.sh SSS](https://skills.sh/docs/faq)
- [ClawHub](https://github.com/openclaw/clawhub) ve [MCP Market başvuru](https://mcpmarket.com/submit)
