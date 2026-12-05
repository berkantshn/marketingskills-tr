"""scripts/dogrula.py için birim testleri (yalnız sentetik veri, geçici klasörler)."""
import json
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import dogrula  # noqa: E402

ATIF = ("> Uyarlandığı orijinal: coreyhaines31/marketingskills — pricing v1.0.0 "
        "(MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB")

KAYIT = {"tr": "fiyatlandirma", "upstream": "pricing", "upstream_version": "1.0.0",
         "upstream_commit": "abc123", "durum": "uyarlandi", "faz": 1}

ADLAR = {"fiyatlandirma", "ab-testi", "odeme-duvari"}


def skill_metni(ad="fiyatlandirma", aciklama="Fiyat kararları için.", surum="1.0.0",
                up_skill="pricing", up_ver="1.0.0", up_commit="abc123",
                govde="İçerik.", atif=ATIF, blok=True):
    ortak = f"\n\n{dogrula.CEVAP_BICIMI_BLOGU}" if blok else ""
    return (
        "---\n"
        f"name: {ad}\n"
        f"description: {aciklama}\n"
        "metadata:\n"
        f"  version: {surum}\n"
        f"  upstream_skill: {up_skill}\n"
        f"  upstream_version: {up_ver}\n"
        f"  upstream_commit: {up_commit}\n"
        "---\n"
        f"{govde}{ortak}\n\n{atif}\n"
    )


def skill_yaz(kok: Path, ad="fiyatlandirma", metin=None, **kw):
    klasor = kok / ad
    klasor.mkdir(parents=True, exist_ok=True)
    (klasor / "SKILL.md").write_text(metin if metin is not None else skill_metni(ad=ad, **kw),
                                     encoding="utf-8", newline="\n")
    return klasor


def seviyeler(bulgular, seviye):
    return [b for b in bulgular if b.seviye == seviye]


class SkillDenetleTest(unittest.TestCase):
    def setUp(self):
        self._t = tempfile.TemporaryDirectory()
        self.kok = Path(self._t.name)
        self.addCleanup(self._t.cleanup)

    def test_gecerli_skill_bulgusuz(self):
        k = skill_yaz(self.kok)
        self.assertEqual(dogrula.skill_denetle(k, KAYIT, ADLAR), [])

    def test_ad_klasorle_uyusmaz(self):
        k = skill_yaz(self.kok, ad="fiyatlandirma", metin=skill_metni(ad="fiyat"))
        b = dogrula.skill_denetle(k, KAYIT, ADLAR)
        self.assertEqual(len(seviyeler(b, "hata")), 1)

    def test_turkce_karakterli_ad_reddedilir(self):
        k = skill_yaz(self.kok, ad="odeme-duvari", metin=skill_metni(ad="odeme-duvarı"))
        b = dogrula.skill_denetle(k, None, ADLAR)
        self.assertTrue(seviyeler(b, "hata"))

    def test_aciklama_251_karakter_hata(self):
        # Claude Code skill listesi bütçesi aşılınca açıklamalar düşer; kısa tutulmalı.
        k = skill_yaz(self.kok, aciklama="a" * 251)
        self.assertTrue(seviyeler(dogrula.skill_denetle(k, KAYIT, ADLAR), "hata"))
        k = skill_yaz(self.kok, aciklama="a" * 250)
        self.assertEqual(dogrula.skill_denetle(k, KAYIT, ADLAR), [])

    def test_500_satir_hata(self):
        def metin(n):
            m = skill_metni(govde="GOVDE")
            fazla = n - len(m.splitlines()) + 1
            return m.replace("GOVDE", "\n".join(["x"] * fazla))
        m500, m499 = metin(500), metin(499)
        self.assertEqual(len(m500.splitlines()), 500)
        self.assertEqual(len(m499.splitlines()), 499)
        k = skill_yaz(self.kok, metin=m500)
        self.assertTrue(seviyeler(dogrula.skill_denetle(k, KAYIT, ADLAR), "hata"))
        k = skill_yaz(self.kok, metin=m499)
        self.assertEqual(dogrula.skill_denetle(k, KAYIT, ADLAR), [])

    def test_crlf_frontmatter(self):
        metin = skill_metni().replace("\n", "\r\n")
        fm, _ = dogrula.frontmatter_oku(metin)
        self.assertEqual(fm["name"], "fiyatlandirma")
        self.assertEqual(fm["metadata"]["version"], "1.0.0")

    def test_crlf_skill_denetle(self):
        k = self.kok / "fiyatlandirma"
        k.mkdir()
        (k / "SKILL.md").write_bytes(skill_metni().replace("\n", "\r\n").encode("utf-8"))
        self.assertEqual(dogrula.skill_denetle(k, KAYIT, ADLAR), [])

    def test_frontmatter_yoksa_valueerror(self):
        with self.assertRaises(ValueError):
            dogrula.frontmatter_oku("merhaba\n")

    def test_frontmatter_tirnak_ve_null(self):
        fm, govde = dogrula.frontmatter_oku(
            '---\nname: "x"\ndescription: \'a: b\'\nmetadata:\n  upstream_skill: null\n---\ngövde\n')
        self.assertEqual(fm["name"], "x")
        self.assertEqual(fm["description"], "a: b")
        self.assertIsNone(fm["metadata"]["upstream_skill"])
        self.assertEqual(govde, "gövde\n")

    def test_esleme_uyusmazligi(self):
        k = skill_yaz(self.kok, up_ver="2.1.6")
        kayit = dict(KAYIT, upstream_version="2.1.7")
        self.assertTrue(seviyeler(dogrula.skill_denetle(k, kayit, ADLAR), "hata"))

    def test_tr_ozel_upstream_null(self):
        atif = "> Türkiye'ye özel skill. marketingskills-tr. Made By FALCREB"
        kayit = {"tr": "fiyatlandirma", "upstream": None, "upstream_version": None,
                 "upstream_commit": None, "durum": "tr-ozel", "faz": 0}
        k = skill_yaz(self.kok, up_skill="null", up_ver="null", up_commit="null", atif=atif)
        self.assertEqual(dogrula.skill_denetle(k, kayit, ADLAR), [])
        k = skill_yaz(self.kok, atif=atif)  # upstream_skill dolu -> hata
        self.assertTrue(seviyeler(dogrula.skill_denetle(k, kayit, ADLAR), "hata"))

    def test_surum_bicimi(self):
        k = skill_yaz(self.kok, surum="1.0")
        self.assertTrue(seviyeler(dogrula.skill_denetle(k, KAYIT, ADLAR), "hata"))

    def test_baglantisiz_referans_hata(self):
        k = skill_yaz(self.kok)
        (k / "references").mkdir()
        (k / "references" / "x.md").write_text("içerik\n", encoding="utf-8")
        self.assertTrue(seviyeler(dogrula.skill_denetle(k, KAYIT, ADLAR), "hata"))

    def test_baglantili_referans_gecer(self):
        k = skill_yaz(self.kok, govde="Bkz. references/x.md ve y.md")
        (k / "references").mkdir()
        (k / "references" / "x.md").write_text("içerik\n", encoding="utf-8")
        (k / "references" / "y.md").write_text("içerik\n", encoding="utf-8")
        self.assertEqual(dogrula.skill_denetle(k, KAYIT, ADLAR), [])

    def test_referans_baska_referanstan_baglanir(self):
        k = skill_yaz(self.kok, govde="Bkz. references/x.md")
        (k / "references").mkdir()
        (k / "references" / "x.md").write_text("bkz. z.md\n", encoding="utf-8")
        (k / "references" / "z.md").write_text("içerik\n", encoding="utf-8")
        self.assertEqual(dogrula.skill_denetle(k, KAYIT, ADLAR), [])

    def test_bilinmeyen_yonlendirme_hata(self):
        k = skill_yaz(self.kok, govde="Bkz. pazarlama:yok-boyle")
        self.assertTrue(seviyeler(dogrula.skill_denetle(k, KAYIT, ADLAR), "hata"))
        k = skill_yaz(self.kok, govde="Bkz. pazarlama:ab-testi")
        self.assertEqual(dogrula.skill_denetle(k, KAYIT, ADLAR), [])

    def test_atif_satiri_eksik_hata(self):
        k = skill_yaz(self.kok, atif="Sadece bir cümle.")
        self.assertTrue(seviyeler(dogrula.skill_denetle(k, KAYIT, ADLAR), "hata"))

    def test_atif_son_satir_degilse_hata(self):
        m = skill_metni() + "\nSonradan eklenen satır.\n"
        k = skill_yaz(self.kok, metin=m)
        self.assertTrue(seviyeler(dogrula.skill_denetle(k, KAYIT, ADLAR), "hata"))

    def test_uyarlama_notlari_atiftan_once_gecer(self):
        k = skill_yaz(self.kok, govde="## Uyarlama notları\n\n- Not.")
        self.assertEqual(dogrula.skill_denetle(k, KAYIT, ADLAR), [])


class CevapBicimiTest(unittest.TestCase):
    def setUp(self):
        self._t = tempfile.TemporaryDirectory()
        self.kok = Path(self._t.name)
        self.addCleanup(self._t.cleanup)

    def test_cevap_bicimi_eksik_hata(self):
        klasor = skill_yaz(self.kok, metin=skill_metni(blok=False))
        hatalar = seviyeler(dogrula.skill_denetle(klasor, KAYIT, ADLAR), "hata")
        self.assertEqual(len(hatalar), 1)
        self.assertIn("Cevap biçimi", hatalar[0].mesaj)

    def test_cevap_bicimi_farkli_hata(self):
        metin = skill_metni().replace("Önce istenen çıktı.", "Önce istenen sonuç.")
        klasor = skill_yaz(self.kok, metin=metin)
        hatalar = seviyeler(dogrula.skill_denetle(klasor, KAYIT, ADLAR), "hata")
        self.assertEqual(len(hatalar), 1)
        self.assertIn("Cevap biçimi", hatalar[0].mesaj)

    def test_blok_madde_numarasini_uydurmayi_yasaklar(self):
        # mevzuat dışındaki skill'lerde madde numarası yok; blok hafızadan numara üretmeyi yasaklamalı
        self.assertIn("numara uydurma", dogrula.CEVAP_BICIMI_BLOGU)

    def test_cevap_bicimi_var_gecer(self):
        klasor = skill_yaz(self.kok)
        self.assertEqual(seviyeler(dogrula.skill_denetle(klasor, KAYIT, ADLAR), "hata"), [])


class TaramaTest(unittest.TestCase):
    def test_abd_kalinti_uyari_ve_susturma(self):
        b = dogrula.abd_kalinti_tara("Aylık $29/ay\n", "a.md")
        self.assertEqual([x.seviye for x in b], ["uyari"])
        self.assertEqual(b[0].satir, 1)
        self.assertEqual(dogrula.abd_kalinti_tara("$29/ay <!-- abd-bilincli -->\n", "a.md"), [])
        self.assertEqual(dogrula.abd_kalinti_tara("Stripe ve iyzico\n", "a.md"), [])
        self.assertEqual(len(dogrula.abd_kalinti_tara("Stripe kullan\n", "a.md")), 1)
        self.assertEqual(len(dogrula.abd_kalinti_tara("CAN-SPAM ve TCPA\n", "a.md")), 2)

    def test_kisisel_bilgi_hata(self):
        desen = ["ornek-sirket"]
        b = dogrula.kisisel_bilgi_tara("Merhaba Ornek-Sirket\n", "a.md", desen)
        self.assertEqual([x.seviye for x in b], ["hata"])
        self.assertEqual(
            dogrula.kisisel_bilgi_tara("github.com/berkantshn/x\n", "a.md", desen), [])
        gercek = "ali" + "@" + "sirket.com.tr"
        b = dogrula.kisisel_bilgi_tara(f"yaz: {gercek}\n", "a.md", desen)
        self.assertEqual([x.seviye for x in b], ["hata"])
        ok = ["noreply@anthropic.com", "ali@example.com", "x@test.example",
              "1234+kisi@users.noreply.github.com", "a@example.org", "a@example.net"]
        for e in ok:
            self.assertEqual(dogrula.kisisel_bilgi_tara(f"{e}\n", "a.md", desen), [], e)

    def test_kod_kopyasi_yer_tutucusu_yalniz_scripts_altinda_serbest(self):
        # Orijinal paketin teardown.mjs yer tutucusu yalnız kod kopyalarında (scripts/) ve
        # testlerde serbesttir; düzyazıda gerçek görünümlü company.com adresi hata verir.
        yer_tutucu = "you" + "@" + "company.com"
        for dosya in ("skills/x/scripts/teardown.mjs", "scripts/dogrula.py", "tests/test_dogrula.py"):
            self.assertEqual(dogrula.kisisel_bilgi_tara(f"{yer_tutucu}\n", dosya, []), [], dosya)
        for dosya in ("skills/x/SKILL.md", "skills/x/references/a.md", "README.md"):
            b = dogrula.kisisel_bilgi_tara(f"{yer_tutucu}\n", dosya, [])
            self.assertEqual([x.seviye for x in b], ["hata"], dosya)


    def test_eposta_yanlis_pozitifler_hata_vermez(self):
        for metin in ("logo" + "@2x.png", "git" + "@github.com:x/y", "paket" + "@v1.2"):
            self.assertEqual(dogrula.kisisel_bilgi_tara(f"{metin}\n", "a.md", []), [], metin)

    def test_yerel_yol_hata_ornek_yol_serbest(self):
        for yol in ("C:" + "\\Users\\biri\\proje", "D:" + "/Users" + "/biri/x", "/home" + "/biri/x",
                    "/Users" + "/biri/x", "Roaming" + "\\AppData" + "\\Local"):
            b = dogrula.kisisel_bilgi_tara(f"{yol}\n", "a.md", [])
            self.assertEqual([x.seviye for x in b], ["hata"], yol)
        for yol in ("C:" + "/Users/you/proje", "/home" + "/user/x", "/Users" + "/ornek/x"):
            self.assertEqual(dogrula.kisisel_bilgi_tara(f"{yol}\n", "a.md", []), [], yol)

    def test_abd_usd_ve_sondan_dolar(self):
        self.assertEqual(len(dogrula.abd_kalinti_tara("Fiyat 5 USD\n", "a.md")), 1)
        self.assertEqual(len(dogrula.abd_kalinti_tara("Sadece 29$ tutar\n", "a.md")), 1)
        self.assertEqual(dogrula.abd_kalinti_tara("USDT yok sayılır\n", "a.md"), [])


def repo_kur(kok: Path, esleme_skills, klasorler=()):
    (kok / "esleme.json").write_text(
        json.dumps({"kaynak_repo": "x/y", "skills": esleme_skills}), encoding="utf-8")
    for ad in klasorler:
        skill_yaz(kok / "skills", ad=ad, metin=skill_metni(ad=ad))


class RepoDenetleTest(unittest.TestCase):
    def setUp(self):
        self._t = tempfile.TemporaryDirectory()
        self.kok = Path(self._t.name)
        self.addCleanup(self._t.cleanup)

    def kayit(self, ad, durum):
        return {"tr": ad, "upstream": "pricing", "upstream_version": "1.0.0",
                "upstream_commit": "abc123", "durum": durum, "faz": 1}

    def test_bos_repo_temiz(self):
        repo_kur(self.kok, [self.kayit("fiyatlandirma", "bekliyor")])
        self.assertEqual(seviyeler(dogrula.repo_denetle(self.kok), "hata"), [])

    def test_gecerli_repo(self):
        repo_kur(self.kok, [self.kayit("fiyatlandirma", "uyarlandi")], ["fiyatlandirma"])
        self.assertEqual(seviyeler(dogrula.repo_denetle(self.kok), "hata"), [])

    def test_bekliyor_ama_klasor_var_hata(self):
        repo_kur(self.kok, [self.kayit("fiyatlandirma", "bekliyor")], ["fiyatlandirma"])
        self.assertTrue(seviyeler(dogrula.repo_denetle(self.kok), "hata"))

    def test_uyarlandi_ama_klasor_yok_hata(self):
        repo_kur(self.kok, [self.kayit("fiyatlandirma", "uyarlandi")])
        self.assertTrue(seviyeler(dogrula.repo_denetle(self.kok), "hata"))

    def test_kayitsiz_klasor_hata(self):
        repo_kur(self.kok, [self.kayit("fiyatlandirma", "bekliyor")], ["baska-skill"])
        self.assertTrue(seviyeler(dogrula.repo_denetle(self.kok), "hata"))

    def test_yerel_desen_dosyasi_uygulanir_ama_taranmaz(self):
        repo_kur(self.kok, [self.kayit("fiyatlandirma", "bekliyor")])
        (self.kok / "yerel").mkdir()
        (self.kok / "yerel" / "kisisel-desenler.txt").write_text(
            "# yorum\n\nornek-sirket\n", encoding="utf-8")
        self.assertEqual(seviyeler(dogrula.repo_denetle(self.kok), "hata"), [])
        (self.kok / "notlar.md").write_text("Ornek-Sirket müşterisi\n", encoding="utf-8")
        self.assertTrue(seviyeler(dogrula.repo_denetle(self.kok), "hata"))

    def test_main_cikis_kodu(self):
        repo_kur(self.kok, [self.kayit("fiyatlandirma", "bekliyor")])
        self.assertEqual(dogrula.main(["--kok", str(self.kok)]), 0)
        repo_kur(self.kok, [self.kayit("fiyatlandirma", "uyarlandi")])
        self.assertEqual(dogrula.main(["--kok", str(self.kok)]), 1)


class YerelBaglantiTest(unittest.TestCase):
    """Kural (a): skills/ altındaki .md dosyalarında yerel bağlantılar çözülmeli."""

    def setUp(self):
        self._t = tempfile.TemporaryDirectory()
        self.kok = Path(self._t.name)
        self.addCleanup(self._t.cleanup)
        self.skill = self.kok / "skills" / "fiyatlandirma"
        (self.skill / "references").mkdir(parents=True)
        (self.skill / "references" / "var.md").write_text("x\n", encoding="utf-8")
        (self.skill / "SKILL.md").write_text("x\n", encoding="utf-8")
        (self.kok / "skills" / "analitik").mkdir()
        (self.kok / "skills" / "analitik" / "SKILL.md").write_text("x\n", encoding="utf-8")

    def tara(self, metin, dosya="SKILL.md"):
        yol = self.skill / dosya
        return dogrula.yerel_baglanti_tara(metin, yol, yol.as_posix(), self.kok / "skills")

    def test_var_olan_baglanti_gecer(self):
        self.assertEqual(self.tara("Bkz. [var](references/var.md) ve [x](references/var.md#bolum)\n"), [])
        self.assertEqual(self.tara("[a](../analitik/SKILL.md)\n"), [])
        self.assertEqual(self.tara("[geri](../SKILL.md)\n", "references/var.md"), [])

    def test_olmayan_baglanti_hata(self):
        b = self.tara("Giriş\nBkz. [yok](references/yok.md)\n")
        self.assertEqual([x.seviye for x in b], ["hata"])
        self.assertEqual(b[0].satir, 2)
        self.assertTrue(seviyeler(self.tara("[s](../yok-skill/SKILL.md)\n"), "hata"))
        self.assertTrue(seviyeler(self.tara("[v](var.md)\n"), "hata"))  # SKILL.md'nin klasörüne göre çözülür

    def test_dis_baglanti_ve_capa_yok_sayilir(self):
        metin = ("[g](https://example.com/a.md) [h](http://example.com) [c](#baslik) "
                 "[m](mailto:a@example.com)\n")
        self.assertEqual(self.tara(metin), [])

    def test_guvensiz_hedefler_dosya_sistemine_dokunmadan_hata(self):
        # UNC, sürücü, mutlak yol, ters bölü ve depo dışına kaçan yollar: exists() hiç çağrılmamalı
        hedefler = ["//host/share/x.md", "\\\\host\\share\\x.md", "C:/x.md", "C:x.md",
                    "/etc/x.md", "references\\var.md", "../../../outside.md",
                    "../../../../../outside.md"]
        for hedef in hedefler:
            with mock.patch.object(Path, "exists", autospec=True) as exists:
                b = self.tara(f"[x]({hedef})\n")
                self.assertEqual([x.seviye for x in b], ["hata"], hedef)
                self.assertFalse(exists.called, hedef)

    def test_ters_tirnakli_guvensiz_yol_dosya_sistemine_dokunmaz(self):
        for hedef in ("references/..\\..\\x.md", "../../../../references/x.md"):
            with mock.patch.object(Path, "exists", autospec=True) as exists:
                b = self.tara(f"`{hedef}`\n")
                self.assertEqual([x.seviye for x in b], ["hata"], hedef)
                self.assertFalse(exists.called, hedef)

    def test_kod_blogu_ve_satir_ici_kod_yok_sayilir(self):
        metin = "```\n[yok](references/yok.md)\n```\n`[yok](references/yok.md)`\n"
        self.assertEqual(self.tara(metin), [])

    def test_ters_tirnakli_referans_yolu_hicbir_skillde_yoksa_hata(self):
        self.assertTrue(seviyeler(self.tara("Bkz. `references/ai-writing-detection.md`\n"), "hata"))
        # başka bir skill'in referansı (adı satırda geçmese de) bulunursa geçer
        (self.kok / "skills" / "analitik" / "references").mkdir()
        (self.kok / "skills" / "analitik" / "references" / "ga4.md").write_text("x\n", encoding="utf-8")
        self.assertEqual(self.tara("`references/var.md` ve `references/ga4.md`\n"), [])
        # yer tutuculu yollar yok sayılır
        self.assertEqual(self.tara("`assets/snippets/{tool}.js` `references/*.md`\n"), [])


class BayatNotTest(unittest.TestCase):
    """Kural (b): yayımlanmış skill'e bağlı "henüz yayımlanmadı(ysa)" / "(yakında)" notu uyarıdır."""

    DURUMLAR = {"analitik": "uyarlandi", "pazaryeri-listeleme": "tr-ozel", "ab-testi": "bekliyor"}

    def tara(self, metin):
        return dogrula.bayat_not_tara(metin, "a.md", self.DURUMLAR)

    def test_yayimlanmis_skille_kosullu_not_uyari(self):
        b = self.tara("Giriş\n`pazarlama:analitik` (henüz yayımlanmadıysa orijinal paketteki `analytics`)\n")
        self.assertEqual([x.seviye for x in b], ["uyari"])
        self.assertEqual(b[0].satir, 2)

    def test_yakinda_ve_kosulsuz_not_uyari(self):
        self.assertEqual(len(self.tara("`pazarlama:pazaryeri-listeleme` (yakında)\n")), 1)
        self.assertEqual(len(self.tara("(`pazarlama:pazaryeri-listeleme`, yakında)\n")), 1)
        self.assertEqual(len(self.tara(
            "`pazarlama:pazaryeri-listeleme` (Türkiye'ye özel, henüz yayımlanmadı)\n")), 1)

    def test_bekleyen_skill_notu_serbest(self):
        self.assertEqual(
            self.tara("`pazarlama:ab-testi` (henüz yayımlanmadıysa orijinal paketteki `ab-testing`)\n"), [])

    def test_not_yalniz_bagli_oldugu_yonlendirmeye_sayilir(self):
        metin = ("`pazarlama:analitik` ile ölç; test için `pazarlama:ab-testi` "
                 "(henüz yayımlanmadıysa orijinal paketteki `ab-testing`)\n")
        self.assertEqual(self.tara(metin), [])

    def test_notsuz_yonlendirme_serbest(self):
        self.assertEqual(self.tara("`pazarlama:analitik` kullan. Çok yakında...\n"), [])

    # Ortak not: birden çok yönlendirme tek bir "orijinal paketteki ..." notunu paylaşır;
    # not içindeki upstream adları esleme.json üzerinden skill'e eşlenir.
    ORTAK_DURUMLAR = {"musteri-arastirmasi": "uyarlandi", "rakip-profili": "uyarlandi",
                      "ilk-kullanim": "uyarlandi", "eposta-akislari": "uyarlandi",
                      "abone-kaybi": "uyarlandi", "satis-destegi": "bekliyor", "analitik": "uyarlandi"}
    UPSTREAM = {"customer-research": "musteri-arastirmasi", "competitor-profiling": "rakip-profili",
                "onboarding": "ilk-kullanim", "emails": "eposta-akislari",
                "churn-prevention": "abone-kaybi", "sales-enablement": "satis-destegi",
                "analytics": "analitik"}

    def ortak_tara(self, metin):
        return dogrula.bayat_not_tara(metin, "a.md", self.ORTAK_DURUMLAR, self.UPSTREAM)

    def test_ortak_not_tum_yayimlanmis_upstream_adlarini_yakalar(self):
        # 5abcea3:skills/reklam-yonetimi/SKILL.md:434 satırı (ikisi de yayımlandı)
        satir = ("- **`pazarlama:musteri-arastirmasi`**, **`pazarlama:rakip-profili`** "
                 "(henüz yayımlanmadıysa orijinal paketteki `customer-research`, "
                 "`competitor-profiling`): reklam metnini ve açıları besleyen müşteri sesi ve rakip dosyaları\n")
        b = self.ortak_tara(satir)
        self.assertEqual(len(b), 2)
        self.assertEqual({x.seviye for x in b}, {"uyari"})
        self.assertTrue(any("musteri-arastirmasi" in x.mesaj for x in b))
        self.assertTrue(any("rakip-profili" in x.mesaj for x in b))

    def test_ortak_not_yalniz_bekleyen_upstream_adi_serbest(self):
        # skills/rakip-buyume-analizi/SKILL.md:366 satırı (yalnız satis-destegi bekliyor)
        satir = ("| 3. aşamada ürünün içinde bulunanların kıyas noktaları | `pazarlama:ilk-kullanim`, "
                 "`pazarlama:eposta-akislari`, `pazarlama:abone-kaybi`, `pazarlama:satis-destegi` "
                 "(henüz yayımlanmadıysa orijinal paketteki `sales-enablement`) |\n")
        self.assertEqual(self.ortak_tara(satir), [])

    def test_ortak_not_ve_segment_kurali_cift_uyari_vermez(self):
        b = self.ortak_tara("`pazarlama:analitik` (henüz yayımlanmadıysa orijinal paketteki `analytics`)\n")
        self.assertEqual(len(b), 1)

    def test_ortak_not_ve_veya_ayiricilari(self):
        b = self.ortak_tara("(henüz yayımlanmadıysa orijinal paketteki `customer-research` ve "
                            "`competitor-profiling` veya `sales-enablement`)\n")
        self.assertEqual(sorted(x.mesaj.split()[0] for x in b),
                         ["pazarlama:musteri-arastirmasi", "pazarlama:rakip-profili"])

    def test_repo_denetle_iki_kurali_uygular(self):
        with tempfile.TemporaryDirectory() as d:
            kok = Path(d)
            kayit = {"tr": "fiyatlandirma", "upstream": "pricing", "upstream_version": "1.0.0",
                     "upstream_commit": "abc123", "durum": "uyarlandi", "faz": 1}
            (kok / "esleme.json").write_text(json.dumps({"skills": [kayit]}), encoding="utf-8")
            govde = "[yok](references/yok.md) `pazarlama:fiyatlandirma` (yakında)"
            skill_yaz(kok / "skills", ad="fiyatlandirma", govde=govde)
            b = dogrula.repo_denetle(kok)
            self.assertTrue(any("bağlantı" in x.mesaj for x in seviyeler(b, "hata")))
            self.assertTrue(any("yayımlan" in x.mesaj for x in seviyeler(b, "uyari")))

    def test_repo_denetle_ortak_notu_esleme_ile_esler(self):
        with tempfile.TemporaryDirectory() as d:
            kok = Path(d)
            kayit = {"tr": "fiyatlandirma", "upstream": "pricing", "upstream_version": "1.0.0",
                     "upstream_commit": "abc123", "durum": "uyarlandi", "faz": 1}
            (kok / "esleme.json").write_text(json.dumps({"skills": [kayit]}), encoding="utf-8")
            govde = "Fiyat için (henüz yayımlanmadıysa orijinal paketteki `pricing`) bak."
            skill_yaz(kok / "skills", ad="fiyatlandirma", govde=govde)
            uyarilar = seviyeler(dogrula.repo_denetle(kok), "uyari")
            self.assertTrue(any("pazarlama:fiyatlandirma" in x.mesaj for x in uyarilar))


if __name__ == "__main__":
    unittest.main()


class TarihKurallariTest(unittest.TestCase):
    """Yıllık tutar işareti (<!-- yillik: YYYY -->) ve eski 'Doğrulama:' tarihleri."""
    BUGUN = __import__("datetime").date(2027, 1, 15)

    def tara(self, metin):
        return dogrula.yillik_isaret_tara(metin, "skills/x/SKILL.md", self.BUGUN)

    def dtara(self, metin):
        return dogrula.eski_dogrulama_tara(metin, "skills/x/SKILL.md", self.BUGUN)

    def test_eskiyen_isaret_uyari(self):
        b = self.tara("Bedel 15.309,60 TL. <!-- yillik: 2026 -->")
        self.assertEqual(len(b), 1)
        self.assertEqual(b[0].seviye, "uyari")
        self.assertEqual(b[0].satir, 1)
        self.assertIn("2026", b[0].mesaj)

    def test_guncel_isaret_bulgusuz(self):
        self.assertEqual(self.tara("Bedel X TL. <!-- yillik: 2027 -->"), [])

    def test_bosluksuz_isaret_gecerli(self):
        b = self.tara("Bedel X TL. <!--yillik:2026-->")
        self.assertEqual([x.seviye for x in b], ["uyari"])

    def test_bozuk_isaret_hata(self):
        for metin in ("Bedel <!-- yillik: 26 -->", "Bedel <!-- yilik: 2026 -->",
                      "Bedel <!-- yıllık: 2025 -->", "Bedel <!-- yillık: 2025 -->",
                      "Bedel <!-- Yillik: 2025 -->", "Bedel <!-- YILLIK: 2025 -->",
                      "Bedel <!-- yillik 2025 -->"):
            b = self.tara(metin)
            self.assertEqual([x.seviye for x in b], ["hata"], metin)

    def test_satir_ici_koddaki_ornek_yok_sayilir(self):
        self.assertEqual(self.tara("Biçim: `<!-- yillik: YYYY -->` ve `<!-- yillik: 2025 -->`."), [])
        liste_metni = "Örnek `<!-- yillik: 2025 -->`"
        self.assertEqual(self.tara(liste_metni + " gerçek <!-- yillik: 2026 -->")[0].seviye, "uyari")

    def test_gelecek_yil_uyari(self):
        b = self.tara("Bedel <!-- yillik: 2028 -->")
        self.assertEqual([x.seviye for x in b], ["uyari"])
        self.assertIn("henüz yürürlükte değil", b[0].mesaj)

    def test_eski_dogrulama_uyari(self):
        self.assertEqual([x.seviye for x in self.dtara("- Doğrulama: 2026-01-14")], ["uyari"])
        self.assertEqual(self.dtara("- Doğrulama: 2026-01-15"), [])

    def test_gecersiz_dogrulama_tarihi_uyari(self):
        self.assertEqual([x.seviye for x in self.dtara("Doğrulama: 2026-13-40")], ["uyari"])

    def _repo(self, kok):
        govde = ("Bedel A TL. <!-- yillik: 2026 -->\n"
                 "Bedel B TL. <!-- yillik: 2027 -->")
        (kok / "esleme.json").write_text(json.dumps({"kaynak_repo": "x/y", "skills": [KAYIT]}),
                                         encoding="utf-8")
        skill_yaz(kok / "skills", metin=skill_metni(govde=govde))

    def test_eskiyenler_json(self):
        with tempfile.TemporaryDirectory() as t:
            kok = Path(t)
            self._repo(kok)
            liste = dogrula.eskiyen_yillik_tutarlar(kok, self.BUGUN)
        self.assertEqual(liste, [{"dosya": "skills/fiyatlandirma/SKILL.md", "satir": 10,
                                  "yil": 2026, "metin": "Bedel A TL. <!-- yillik: 2026 -->"}])

    def test_main_eskiyenler_json_cikis_sifir(self):
        import io
        with tempfile.TemporaryDirectory() as t:
            kok = Path(t)
            self._repo(kok)
            with mock.patch("sys.stdout", new_callable=io.StringIO) as cikti:
                kod = dogrula.main(["--kok", str(kok), "--bugun", "2027-01-15",
                                    "--eskiyenler-json"])
        self.assertEqual(kod, 0)
        self.assertEqual(len(json.loads(cikti.getvalue())), 1)

    def test_main_eskiyen_tutar_cikis_kodunu_bozmaz(self):
        with tempfile.TemporaryDirectory() as t:
            kok = Path(t)
            self._repo(kok)
            self.assertEqual(dogrula.main(["--kok", str(kok), "--bugun", "2027-01-15"]), 0)
