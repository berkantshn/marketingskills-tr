# Changelog

Bu proje [Keep a Changelog](https://keepachangelog.com/tr/1.1.0/) formatını takip eder.

## [Unreleased]

## [0.1.0] - 2026-11-30

### Eklenenler
- Repo iskeleti: tasarım belgesi, Faz 0-1 uygulama planı, plugin dosyaları ve orijinal paketle 55 kayıtlık eşleme (`esleme.json`).
- Altyapı: depo doğrulayıcısı (`scripts/dogrula.py`), orijinale göre güncellik kontrolü (`scripts/guncellik_kontrol.py`) ve proje bazında kurulum betiği (`install.py`).
- İlk iki skill: `urun-pazarlama` (işletme bilgi dosyası) ve Türkiye'ye özel `pazarlama-mevzuati` (KVKK, İYS, Tüketici Kanunu başvuru skill'i).

- Faz 1: abonelik ve mobil uygulama için 8 skill: `fiyatlandirma`, `odeme-duvari`, `uygulama-magazasi`, `ilk-kullanim`, `kayit-akisi`, `abone-kaybi`, `eposta-akislari`, `sms-ve-whatsapp`.
- Bu skill'ler Türkiye'ye uyarlandı: TL fiyatlandırma, App Store/Google Play, iyzico/PayTR gibi yerel ödeme yolları, İYS ve KVKK atıfları.

### Düzeltmeler
- Kurulum betiği artık boş cevapla şu anki klasöre kurmaz; proje yolu yazılmalı ve indirilen paketin kendi klasörü reddedilir.
- Betiği tekrar çalıştırmak plugin kuruluysa kataloğu yeniler ve plugin'i günceller (önceden hiçbir şey yapmıyordu).
- Plugin sürümü artık commit numarasından türetilir (`plugin.json` içindeki sabit `version` kaldırıldı); böylece içerik düzeltmeleri kullanıcılara ulaşır.
- Faz 1 incelemesi sonrası: Apple'ın otomatik yenilenen abonelik fiyatlarını kur/vergi değişiminde kendiliğinden değiştirmediği düzeltildi; mevzuat atıf kuralı tüm skill'lerde birleştirildi, KVKK'ya ölçülülük ilkesi eklendi, belirsiz mesaj türleri "teyit gerekenler" listesinde toplandı.
