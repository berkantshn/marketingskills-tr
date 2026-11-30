# Changelog

Bu proje [Keep a Changelog](https://keepachangelog.com/tr/1.1.0/) formatını takip eder.

## [Unreleased]

### Eklenenler
- Repo iskeleti: tasarım belgesi, Faz 0-1 uygulama planı, plugin dosyaları ve orijinal paketle 55 kayıtlık eşleme (`esleme.json`).
- Altyapı: depo doğrulayıcısı (`scripts/dogrula.py`), orijinale göre güncellik kontrolü (`scripts/guncellik_kontrol.py`) ve proje bazında kurulum betiği (`install.py`).
- İlk iki skill: `urun-pazarlama` (işletme bilgi dosyası) ve Türkiye'ye özel `pazarlama-mevzuati` (KVKK, İYS, Tüketici Kanunu başvuru skill'i).

### Düzeltmeler
- Kurulum betiği artık boş cevapla şu anki klasöre kurmaz; proje yolu yazılmalı ve indirilen paketin kendi klasörü reddedilir.
- Betiği tekrar çalıştırmak plugin kuruluysa kataloğu yeniler ve plugin'i günceller (önceden hiçbir şey yapmıyordu).
- Plugin sürümü artık commit numarasından türetilir (`plugin.json` içindeki sabit `version` kaldırıldı); böylece içerik düzeltmeleri kullanıcılara ulaşır.
