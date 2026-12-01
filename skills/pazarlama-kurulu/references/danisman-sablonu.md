# Kendi Danışmanını Ekleme Şablonu

Kurula bir danışman eklemek için bu yapıyı kopyala. Kendi danışmanlarını skill klasörüne değil, projendeki `.agents/danismanlar/<kucuk-harf-tireli-ad>.md` dosyasına kaydet; böylece skill güncellemelerinden etkilenmezler. (Orijinal İngilizce paketle kurulmuş projelerde aynı dosyalar `.agents/advisors/` altında olabilir; oradakiler de okunur.)

İki tür danışman vardır ve ikisinin dayanak ölçüsü farklıdır:

- **Kamuya açık kişiler** (kurulda olmayan tanınmış bir pazarlamacı): Her çerçeve ve her tutum, o kişinin yayımladığı veya söylediği bir şeye dayanmalıdır. Yazmadan önce araştır, kaynak göster, kurul dosyalarındaki dayanak kurallarının aynısına uy. Kaynak bulunamayan görüş yazılmaz; kaynağı az olan kişi için dosya açılmaz, kullanıcıya bu söylenir. Hangi ülkeden olursa olsun her kamuya açık kişi için kural aynıdır: yalnız kişinin kendi kitabı, yazısı, konuşması gibi doğrulanabilir kaynaklar; ikinci elden aktarılan söz veya "şöyle derdi" tahmini yok.
- **Özel danışmanlar** (eski yöneticin, en iyi müşterin, finans direktörün): Tutumları ve pratik kurallarını *kullanıcı* verir. Ajan gerçek bir özel kişiye görüş uyduramaz; şablonu kullanıcıyla konuşarak doldurur. Dosyada kişinin adı yerine rolünü kullanmak (ör. "eski satış müdürüm") daha güvenlidir; ad, iletişim bilgisi veya kişiyi tanıtan başka ayrıntılar kişisel veridir ve paylaşılan bir depoya girmemelidir. Kısa özet bilgi amaçlıdır, hukuki tavsiye değildir; ayrıntı: `pazarlama:pazarlama-mevzuati`, `references/kvkk.md`.

---

```markdown
# [Ad Soyad veya rol]

**Mercek:** [Tek cümle: pazarlama sorunlarına bakışının kendine özgü yolu.]

## Temel çerçeveler

- **[Çerçeve adı]** ([kaynak, yıl]): [1-2 cümlelik doğru tanım.]
- …toplam 3-6. Başkasından alınmışsa bunu belirt.

## Belgelenmiş tutumlar

- [Gerçekten savunduğu güçlü bir görüş]: *[kaynak]*
- …toplam 5-8. En az bir aykırı tutum ekle; hiç sevilmeyen görüşü
  olmayan bir kişilik, işe yarar bir ayrışma üretmez.

## İmza soruları

- [Her pazarlama sorununda karakteristik olarak sorduğu bir soru]
- …toplam 3-5. Oturumda danışmanın görüşü bunlarla açılır.

## En iyi olduğu alanlar / kör noktalar

**En iyi olduğu alanlar:** [merceğinin gerçekten aydınlattığı sorun türleri]
**Kör noktalar:** [belgelenmiş eleştiriler veya kabul edilmiş sınırlar;
muhalefetini süs değil dürüst kılan budur]

## Ses notları

[2-3 cümle: cümle ritmi, sevdiği benzetmeler, ton, alışkanlıklar.
Söz uydurmadan onun üslubuyla yazmaya yetecek kadar.]

## Temel eserler

- *[Başlık]* ([yıl]): [kişiliğe ne kattığını anlatan bir satır]
```

---

**Kendi danışmanını kurula oturtmak:** Kurulu toplarken dosyadaki adını veya rolünü an ("eski satış müdürümü de kurula al"). Ajan dosyayı `.agents/danismanlar/` klasöründen yükler ve onu kurulun diğer dosyaları gibi ele alır; dayanak kuralları da aynen geçerlidir: uydurma alıntı yok, uydurma onay veya kınama yok.
