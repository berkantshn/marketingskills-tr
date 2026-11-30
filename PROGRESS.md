# PROGRESS

### [2026-11-30 - DESKTOP-RONHK6V]
- **Yapılanlar & Kararlar:** Faz 1 (8 skill: fiyatlandirma, odeme-duvari, uygulama-magazasi, ilk-kullanim, kayit-akisi, abone-kaybi, eposta-akislari, sms-ve-whatsapp) tamamlandı. README durum tablosu (10 skill hazır), Deneme cümleleri ve CHANGELOG `[0.1.0] - 2026-11-30` hazırlandı; `plugin.json`'a bilerek sürüm eklenmedi, `marketplace.json` `metadata.version` 0.1.0. Gerçek oturum denemesi (3 cümle: abonelik paywall, SMS/WhatsApp, ASO): üçünde de doğru `pazarlama:` skill'i tetiklendi, yanıtlar Türkçe ve Türkiye'ye uygun (önce bağlam soruları soruyor).
- **Son Commit:** 47986b2 feat: add sms-ve-whatsapp skill adapted from sms
- **Aktif Branch:** feature/faz-1
- **Sıradaki İlk İş (Next Action):** Faz 2 planı (v0.1.0 kararlarından sonra: repoyu public yapma ve v0.1.0 tag'i için kullanıcı onayı).
- **Bilinen Sorunlar / Dikkat Edilmesi Gerekenler:** Faz 1 PR'ı için bağımsız inceleme, güncellik kontrolü ve push/PR/merge adımları (Görev 15 Adım 3-6) bekliyor. Public öncesi karar: bilgisayar adı ve commit yazarı adı.

### [2026-11-30 - DESKTOP-RONHK6V]
- **Yapılanlar & Kararlar:** Faz 0 tamamlandı: doğrulama (`scripts/dogrula.py`), güncellik kontrolü (`scripts/guncellik_kontrol.py`), proje bazında yükleyici (`install.py`; yol zorunlu, tekrar çalıştırınca günceller), `pazarlama-mevzuati` (resmi kaynaklarla doğrulanmış; doğrulanamayanlar `teyit-gerekenler.md`'de) ve `urun-pazarlama` skill'leri, README. Bağımsız inceleme: mevzuat örneklemi 14 doğru / 0 yanlış; önemli bulgular düzeltildi. Plugin sürümü sabitlenmedi (kurulumlar commit'i izler). İndirimde referans fiyat süresi mallar için 10 gün (eski 30 gün bilgisi düzeltildi).
- **Son Commit:** 5785439 chore: address minor review findings
- **Aktif Branch:** feature/faz-0
- **Sıradaki İlk İş (Next Action):** Kullanıcı Faz 0'ın süre/kullanım ölçümüne bakıp Faz 1'e (abonelik ve mobil, 8 skill) karar verecek.
- **Bilinen Sorunlar / Dikkat Edilmesi Gerekenler:** Proje ve kullanıcı düzeyindeki otomatik güncelleme anahtarlarının işe yaradığı doğrulanamadı (README dürüstçe söylüyor; elle güncelleme yolu çalışıyor). Faz 1 adayları: install.py'de `cwd=proje` sağlamlaştırması, `--kaldir` sonrası katalog kaydı, `install.main` için doğrudan test. Public öncesi karar: PROGRESS.md'deki bilgisayar adı ve commit yazarı adı.

### [2026-11-30 - DESKTOP-RONHK6V]
- **Yapılanlar & Kararlar:** Tasarım belgesi (takipli bire bir uyarlama + proje bazında plugin) ve Faz 0-1 uygulama planı onaylandı. Repo iskeleti oluşturuldu. Kullanıcı kararı: önce Faz 0 yapılıp süre/kota ölçülecek, Faz 1'e sonra karar verilecek.
- **Son Commit:** ilk yükleme, commit yok
- **Aktif Branch:** main
- **Sıradaki İlk İş (Next Action):** Faz 0 (planın Görev 2-7'si): doğrulama ve güncellik script'leri, yükleyici, mevzuat skill'i, urun-pazarlama skill'i, Faz 0 PR'ı.
- **Bilinen Sorunlar / Dikkat Edilmesi Gerekenler:** Repo private; public yapmak ve v0.1.0 tag'i kullanıcı onayı ister. Orijinal paket hızlı değişiyor: her faz başında `scripts/guncellik_kontrol.py` çalıştırılmalı.
