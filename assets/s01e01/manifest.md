Warning: truncated output (original token count: 1245)
Total output lines: 56

# S01E01 — Görsel / ses üretim manifesti

**Bölüm:** 1 — Gizemli Yumurta  
**Ad notu:** “Türkemon” ticari araştırma tamamlanana kadar placeholder'dır.  
**Durum:** Tamamlandı. Yedi 16:9 sahne karesi ve 9 dakikalık hareketli 2D animatik render edildi; 1920×1080, 24 fps, AV1 + AAC, 540 saniye.

**V03 teslimi:** `s01e01_v03_egg_discovery.png` — 1920×1080, 16:9 son kare; `s01e01_v03_egg_discovery_2k.png` — 2560×1440 ana render. Taş odada yumurta keşfi; görüntü kontrol edildi, metin/logo yok. Diğer kareler V01–V07 adlandırmasıyla eklendi.

Her görsel promptunda sıra SAHNE → ÖZNE → EYLEM → DETAY → KISITLAMA → ÇIKTI olarak korunur. Hepsi 16:9, 1920x1080 teslim ölçüsündedir; 2K ana render ayrıca korunur.

## V01 — Açılış: Kapadokya esintili köy
**SAHNE:** Geniş plan, Anadolu'da Kapadokya esintili taş köy, sabah.
**ÖZNE:** Kırmızı ve krem tonlarında özgün taş evler, uzakta yumuşak kaya tepeleri; kadrajın alt kenarında küçük görünen iki çocuk gezgin.
**EYLEM:** Çocuklar haritaya bakarak patikaya doğru yürür.
**DETAY:** Temiz çizgili 2D animasyon, sınırlı toprak ve turkuaz palet, düz renk ve hafif gölge, şiddetsiz dostça atmosfer, soldan sıcak sabah ışığı.
**KISITLAMA:** metin yok, watermark yok, gerçekçi fotoğraf stili yok, Pokémon benzeri top/rozet yok. Bilinen serilere ait karakter, yaratık veya simge yok.
**ÇIKTI:** 16:9, 1920x1080, Bölüm 1 açılış karesi.

## V02 — Eski su yolu
**SAHNE:** Orta geniş plan, kuru taş su kanalı, Anadolu köyü dışında, sabah.
**ÖZNE:** Duru ve Ece; 12 yaşlarında iki genç kahraman, günlük ve yaşa uygun kıyafetler, özgün renk blokları.
**EYLEM:** Duru taş üzerindeki kıvrımlı oymayı haritasındaki çizgiyle karşılaştırırken Ece güvenli basamakları işaret eder.
**DETAY:** Temiz çizgili 2D animasyon, sınırlı toprak paleti, sade kaya ve bitkiler, hafif gölge, soldan sıcak gün ışığı.
**KISITLAMA:** metin yok, watermark yok, gerçekçi fotoğraf stili yok, Pokémon benzeri top/rozet yok. Haritada okunabilir yazı veya bilinen bir seriye ait simge yok.
**ÇIKTI:** 16:9, 1920x1080, Bölüm 1 sahne 2.

## V03 — Gizemli yumurta
**SAHNE:** İç mekân geniş plan, esk…245 tokens truncated…y, uzun dalgalanan kuyruk, kehribar gözler, boyunda eski desenli kemer. Ses: derin, sakin, yankılı.
**EYLEM:** Bozkurt uzakta bir an görünür; kuru yaprakları çevresinde küçük bir rüzgâr halkası döndürür ve sonra sessizce kaybolur.
**DETAY:** Temiz çizgili 2D animasyon, sınırlı buz mavisi, gümüş ve kaya paleti, düz renk + hafif gölge, siluet dostça ve sakin, geçide soldan gün ışığı.
**KISITLAMA:** metin yok, watermark yok, gerçekçi fotoğraf stili yok, Pokémon benzeri top/rozet yok. Saldırı, diş gösterme, başka seriye benzeyen tasarım veya simge yok.
**ÇIKTI:** 16:9, 1920x1080, Bölüm 1 gizemli karşılaşma karesi.

## V05 — İlk ritim / bölüm sonu
**SAHNE:** Yakın plan, eski su odasındaki oyma taş yatak, sabah.
**ÖZNE:** Turkuaz ve bakır soyut motifli yumurta; kadraj arkasında odak dışı Duru ve Ece.
**EYLEM:** Yumurta iki kısa ve bir uzun ışık ritmiyle parlar; çatlamaz ve açılmaz.
**DETAY:** Temiz çizgili 2D animasyon, sınırlı palet, düz renk + hafif gölge, yumurtaya soldan sıcak ışık ve motiflerde hafif turkuaz yansıma.
**KISITLAMA:** metin yok, watermark yok, gerçekçi fotoğraf stili yok, Pokémon benzeri top/rozet yok. Harf, logo, çatlama, içinden yaratık çıkması veya başka esere özgü simge yok.
**ÇIKTI:** 16:9, 1920x1080, Bölüm 1 final karesi.

## Ses / video teslim listesi
- `s01e01_dialogue.flac` — diyalog ve anlatıcı stem'i; yerel sentetik Türkçe ses, taslak kaydı.
- `s01e01_ambience.flac` — düşük seviyeli sentetik ambiyans stem'i.
- `s01e01_sfx.flac` — final yumurta ritmi için iki kısa + bir uzun yumuşak tını.

- `s01e01_episode_animation.mp4` — tamamlanmış 9:00 çıktı: 1920×1080, 24 fps, AV1 video + AAC ses; hareketli kamera, dissolve geçişleri, su/yaprak/rüzgâr izleri ve yumurta ışık katmanı.
- `s01e01_preview.jpg` — 08:45 final sahne önizlemesi.
- `../../scripts/build_s01e01.ps1` — video render komutu.

Animasyon türü: kamera, geçiş ve 2D efekt hareketleri içeren animatik; tam rig'lenmiş karakter kare animasyonu değildir. Sentetik TTS ses taslağı nihai oyuncu kaydı değildir.

Diyalogdaki özel ad telaffuzu: Türkemon = “Tür-ke-mon”; Bozkurt = “Boz-kurt”; Kapadokya = “Ka-pa-dok-ya”. Video kareleri, ses stem'leri ve MP4 teslimi üretildi. “Türkemon” marka araştırması yapılana kadar placeholder olarak kalır.

