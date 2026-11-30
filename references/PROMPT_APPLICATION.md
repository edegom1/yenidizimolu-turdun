# Açık kaynak prompt ilkelerini uygulama notu

Bu belge, [kaynak envanterindeki](README.md) açık kaynak rehberlerin genel yöntemlerini Türkemon üretim akışına uyarlar. Kaynaklardan uzun metin veya örnek kopyalanmamıştır.

## Türkemon görsel prompt kontrolü

Üretim promptunu her zaman şu sabit sırayla yaz:

1. **SAHNE:** Plan türü, mekân, zaman, kadrajın amacı.
2. **ÖZNE:** Karakter varsa `prompts/CHARACTERS.md` içindeki sabit tanım aynen; diğer özneler somut biçimde.
3. **EYLEM:** Görülebilir, tek ve anlaşılır eylem.
4. **DETAY:** Kompozisyon, arka plan, sınırlı palet, düz renk/hafif gölge, ışığın yönü ve gerekiyorsa malzeme.
5. **KISITLAMA:** Ana promptta zorunlu olan yasaklı içerik satırını aynen ekle; bu işe özgü diğer dışlamaları ekle.
6. **ÇIKTI:** 16:9, 1920x1080 ve bölüm/sahne kodu.

### Kısa kalite kontrolü
- Sıra değişmiş mi? Belirsiz sıfat yerine görünür özellik yazılmış mı?
- Sahne, özne ve eylem ilk okumada anlaşılır mı?
- Işık yönü açık mı? Karakter tasarımı sabit metinle aynı mı?
- Telifli karakter/marka/stil çağrışımı, top/rozet veya istemsiz yazı riski açıkça dışlanmış mı?
- Revizyon gerekiyorsa yalnızca bir görsel değişkeni değiştiren yeni bir sürüm hazırla; önceki çıktıyı ezme.

Bu kontrol listesi ana promptta verilen kuralları sadeleştirmez veya değiştirmez. Eksik bilgi olduğunda mevcut repo bağlamından güvenli varsayım yapılabiliyorsa uygula ve varsayımı promptta belirt.
