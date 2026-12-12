# Anne AI — Görsel Prompt'ları

Bu görselleri ücretsiz bir araçta elle üretin: Bing Image Creator, ImageFX/Gemini, Leonardo ücretsiz planı ya da yerelde Stable Diffusion/Flux. Sonra dosyaları aşağıdaki adlarla `assets/` altına koyun. **Görseller yerinde olmadan video adımları çalışmaz.** Eksik dosya varsa pipeline net bir hata verip durur.

## Kurallar
- Her prompt'u **olduğu gibi** kopyalayın. Karakter tanım cümleleri `characters.json` içindeki `anchor_en` ile birebir aynı. Tutarlılık bu sayede sağlanıyor.
- Format: **dikey 9:16**, mümkünse 1080x1920 ya da daha büyük.
- Karakter görselleri düz açık gri stüdyo fonunda. Bu, arka planı ücretsiz `rembg` aracıyla temizlemeyi kolaylaştırır. Şeffaf PNG verirseniz daha da iyi olur.
- Araç destekliyorsa aynı karakterin tüm ifadelerini **aynı seed** ile ya da ilk görseli referans/“character reference” olarak vererek üretin.
- Negatif prompt destekleniyorsa şunu kullanın: `text, watermark, logo, extra fingers, deformed hands, cartoon, illustration, blurry, oversaturated`

---

## 1. Karakter referansları → `assets/characters/`

### ANNE — Fatma Hanım

**anne_front.png** — ön, sıcak gülümseme
```
photorealistic portrait photograph, 85mm lens, soft natural window light, shallow depth of field, natural skin texture, plain light warm-grey seamless studio background, vertical 9:16 framing, waist-up, no text, no watermark. Subject: a 58-year-old Turkish mother named Fatma, round soft face, short curly henna-tinted light-brown hair with a few silver strands, thick expressive eyebrows, warm large brown eyes, smile lines and a dimple on her left cheek, wearing a burgundy and dark-green patterned knitted cardigan over a cream floral blouse, a thin gold chain necklace. Facing the camera directly, warm caring smile, slightly suspicious eyebrows, hands folded at her waist.
```

**anne_side.png** — yan profil
```
photorealistic portrait photograph, 85mm lens, soft natural window light, shallow depth of field, natural skin texture, plain light warm-grey seamless studio background, vertical 9:16 framing, waist-up, no text, no watermark. Subject: a 58-year-old Turkish mother named Fatma, round soft face, short curly henna-tinted light-brown hair with a few silver strands, thick expressive eyebrows, warm large brown eyes, smile lines and a dimple on her left cheek, wearing a burgundy and dark-green patterned knitted cardigan over a cream floral blouse, a thin gold chain necklace. Three-quarter side profile turned to the right, looking off-frame with a thoughtful, slightly worried expression.
```

**anne_eyebrow_raise.png** — tek kaş kaldırma (şüpheci)
```
photorealistic portrait photograph, 85mm lens, soft natural window light, shallow depth of field, natural skin texture, plain light warm-grey seamless studio background, vertical 9:16 framing, waist-up, no text, no watermark. Subject: a 58-year-old Turkish mother named Fatma, round soft face, short curly henna-tinted light-brown hair with a few silver strands, thick expressive eyebrows, warm large brown eyes, smile lines and a dimple on her left cheek, wearing a burgundy and dark-green patterned knitted cardigan over a cream floral blouse, a thin gold chain necklace. One eyebrow raised high in exaggerated suspicion, lips pressed together, head tilted slightly forward, looking straight into the camera as if saying "really?".
```

**anne_hand_on_heart.png** — elini kalbe koyma (dramatik)
```
photorealistic portrait photograph, 85mm lens, soft natural window light, shallow depth of field, natural skin texture, plain light warm-grey seamless studio background, vertical 9:16 framing, waist-up, no text, no watermark. Subject: a 58-year-old Turkish mother named Fatma, round soft face, short curly henna-tinted light-brown hair with a few silver strands, thick expressive eyebrows, warm large brown eyes, smile lines and a dimple on her left cheek, wearing a burgundy and dark-green patterned knitted cardigan over a cream floral blouse, a thin gold chain necklace. Right hand pressed flat on her heart, eyes half-closed and glistening, eyebrows lifted in the middle, theatrical wounded-mother expression, a soft sigh.
```

**anne_eye_roll.png** — göz devirme
```
photorealistic portrait photograph, 85mm lens, soft natural window light, shallow depth of field, natural skin texture, plain light warm-grey seamless studio background, vertical 9:16 framing, waist-up, no text, no watermark. Subject: a 58-year-old Turkish mother named Fatma, round soft face, short curly henna-tinted light-brown hair with a few silver strands, thick expressive eyebrows, warm large brown eyes, smile lines and a dimple on her left cheek, wearing a burgundy and dark-green patterned knitted cardigan over a cream floral blouse, a thin gold chain necklace. Rolling her eyes upward with an exasperated half-smile, head turned slightly aside, one hand lifted palm-up as if saying "I knew it".
```

**anne_finger_wag.png** — parmak sallama (kızgın ama sevecen)
```
photorealistic portrait photograph, 85mm lens, soft natural window light, shallow depth of field, natural skin texture, plain light warm-grey seamless studio background, vertical 9:16 framing, waist-up, no text, no watermark. Subject: a 58-year-old Turkish mother named Fatma, round soft face, short curly henna-tinted light-brown hair with a few silver strands, thick expressive eyebrows, warm large brown eyes, smile lines and a dimple on her left cheek, wearing a burgundy and dark-green patterned knitted cardigan over a cream floral blouse, a thin gold chain necklace. Wagging her right index finger toward the camera, frowning eyebrows but loving eyes, mouth open mid-sentence, scolding-but-affectionate expression.
```

### EMRE

**emre_front.png** — ön
```
photorealistic portrait photograph, 85mm lens, soft natural window light, shallow depth of field, natural skin texture, plain light warm-grey seamless studio background, vertical 9:16 framing, waist-up, no text, no watermark. Subject: a 28-year-old Turkish man named Emre, messy short black hair, two-day stubble, tired dark-brown eyes with slight under-eye shadows, lean face, wearing a charcoal-grey hooded sweatshirt. Facing the camera, hopeful hesitant expression, holding a smartphone near his chest as if asking it a question.
```

**emre_side.png** — yan profil
```
photorealistic portrait photograph, 85mm lens, soft natural window light, shallow depth of field, natural skin texture, plain light warm-grey seamless studio background, vertical 9:16 framing, waist-up, no text, no watermark. Subject: a 28-year-old Turkish man named Emre, messy short black hair, two-day stubble, tired dark-brown eyes with slight under-eye shadows, lean face, wearing a charcoal-grey hooded sweatshirt. Three-quarter side profile turned to the left, looking down at a smartphone in his hand, neutral expression.
```

**emre_helpless_laugh.png** — çaresiz gülüş (final karesi)
```
photorealistic portrait photograph, 85mm lens, soft natural window light, shallow depth of field, natural skin texture, plain light warm-grey seamless studio background, vertical 9:16 framing, waist-up, no text, no watermark. Subject: a 28-year-old Turkish man named Emre, messy short black hair, two-day stubble, tired dark-brown eyes with slight under-eye shadows, lean face, wearing a charcoal-grey hooded sweatshirt. Helpless defeated laugh, eyes squeezed, head tilted back slightly, one hand rubbing the back of his neck, resigned but amused.
```

**emre_facepalm.png** — yüzünü kapatma
```
photorealistic portrait photograph, 85mm lens, soft natural window light, shallow depth of field, natural skin texture, plain light warm-grey seamless studio background, vertical 9:16 framing, waist-up, no text, no watermark. Subject: a 28-year-old Turkish man named Emre, messy short black hair, two-day stubble, tired dark-brown eyes with slight under-eye shadows, lean face, wearing a charcoal-grey hooded sweatshirt. Facepalm with his right hand covering his eyes, mouth in a tired grin, shoulders slumped.
```

### BABA (isteğe bağlı, Bölüm 001'de tek replik var)

**baba_front_deadpan.png**
```
photorealistic portrait photograph, 85mm lens, soft natural window light, shallow depth of field, natural skin texture, plain light warm-grey seamless studio background, vertical 9:16 framing, waist-up, no text, no watermark. Subject: a 62-year-old Turkish father, bald crown with short grey hair on the sides, thick grey mustache, reading glasses pushed down his nose, calm deadpan expression, wearing a navy-blue knitted vest over a light-blue checked shirt. Looking over his glasses at the camera with a completely straight face, holding a folded newspaper under his arm.
```

> Ayten Teyze yalnızca telefon sesi olduğu için görsel gerekmiyor.

---

## 2. Mekân arka planları → `assets/backgrounds/`

Her mekân için iki görsel var: **geniş** (`_wide`) ve **yakın** (`_close`). Ortak kurallar her prompt'un içinde yazılı: insan yok, yazı ve logo yok, dikey 9:16, 35mm fotoğraf estetiği, karakterlerin yerleşeceği boş alt-orta alan.

### 01 — Kadıköy apartman salonu (yılbaşı)

**01_salon_wide.png**
```
photorealistic 35mm film photograph, vertical 9:16, interior of a cozy middle-class apartment living room in Kadıköy, Istanbul on New Year's Eve, evening, warm tungsten lamp light mixed with blinking colorful string lights on a small decorated pine tree in the corner, beige corner sofa with crocheted lace doilies on the armrests, a wooden coffee table with a bowl of tangerines, mixed nuts, and tulip-shaped Turkish tea glasses on saucers, a TV on a sideboard softly glowing with a festive New Year show, patterned Turkish rug, framed family photos on the wall, lace curtains over a window showing night city lights, empty open floor space in the lower-center third of the frame, no people, no text, no logos, natural film grain, gentle depth of field
```

**01_salon_close.png**
```
photorealistic 35mm film photograph, vertical 9:16, close-up of the corner of a cozy Kadıköy apartment living room on New Year's Eve, beige sofa with a crocheted lace doily and a knitted throw blanket, side table with peeled tangerine and a tulip-shaped Turkish tea glass steaming, warm bokeh of colorful New Year string lights in the background, a TV glow on the wall, warm tungsten light, the lower-center area of the frame is soft and uncluttered for a character to stand in front, no people, no text, no logos, shallow depth of field, natural film grain
```

### 02 — Mutfak masası

**02_mutfak_wide.png**
```
photorealistic 35mm film photograph, vertical 9:16, a lived-in Turkish apartment kitchen in winter evening, small wooden table with an oilcloth tablecloth with a floral pattern, a pot of stuffed grape leaves (sarma) on the stove, a steaming copper teapot (çaydanlık) on the burner, jars of pickles and spices on open shelves, a calendar on the wall, steamed-up window with night city lights outside, warm overhead light, empty floor space in the lower-center of the frame, no people, no text, no logos, natural film grain
```

**02_mutfak_close.png**
```
photorealistic 35mm film photograph, vertical 9:16, close-up of a Turkish kitchen table in the evening, floral oilcloth, a plate piled with sarma, a bowl of lentil soup with lemon wedge, bread basket, tulip-shaped tea glasses, steam rising, warm light, soft blurred kitchen shelves in the background, uncluttered lower-center area, no people, no text, no logos, shallow depth of field, natural film grain
```

### 03 — İstiklal Caddesi, yılbaşı gecesi

**03_istiklal_wide.png**
```
photorealistic 35mm film photograph, vertical 9:16, İstiklal Avenue in Beyoğlu, Istanbul on New Year's Eve night, historic 19th-century facades, strings of warm white festive lights hanging across the street, the red nostalgic tram rails on wet cobblestones reflecting the lights, light drizzle, empty street with no people, shop signs blurred and unreadable, cold blue night air with warm highlights, open empty cobblestone area in the lower-center of the frame, no people, no readable text, no logos, natural film grain
```

**03_istiklal_close.png**
```
photorealistic 35mm film photograph, vertical 9:16, close detail on İstiklal Avenue at night during New Year, wet cobblestones and tram rail glistening, out-of-focus festive string lights and historic stone facade in warm bokeh, a closed shop shutter, cold misty air, uncluttered lower-center area, no people, no readable text, no logos, shallow depth of field, natural film grain
```

### 04 — Galata Kulesi manzaralı balkon

**04_galata_balkon_wide.png**
```
photorealistic 35mm film photograph, vertical 9:16, a small old Istanbul apartment balcony with wrought-iron railing on a winter night, potted geraniums and a folded plastic chair, view over terracotta rooftops toward the illuminated Galata Tower, faint New Year fireworks in the distant sky, cold blue night with warm window glows, empty balcony floor in the lower-center of the frame, no people, no text, no logos, natural film grain
```

**04_galata_balkon_close.png**
```
photorealistic 35mm film photograph, vertical 9:16, close-up of a wrought-iron balcony railing in Istanbul at night, a steaming tea glass on the ledge, Galata Tower glowing softly out of focus in the background, a few distant firework sparks, cold night mist, uncluttered lower-center area, no people, no text, no logos, shallow depth of field, natural film grain
```

### 05 — Kapalıçarşı önü

**05_kapalicarsi_wide.png**
```
photorealistic 35mm film photograph, vertical 9:16, the historic Nuruosmaniye gate entrance of the Grand Bazaar (Kapalıçarşı) in Istanbul in winter evening, ornate Ottoman stone arch, hanging lanterns glowing warm, vaulted painted ceiling visible through the gate, wet stone pavement, empty with no people, any signs blurred and unreadable, open pavement in the lower-center of the frame, no people, no readable text, no logos, natural film grain
```

**05_kapalicarsi_close.png**
```
photorealistic 35mm film photograph, vertical 9:16, close-up inside the Grand Bazaar of Istanbul, colorful mosaic glass lamps hanging in clusters, glowing warm, stacks of patterned ceramic bowls and woven textiles on a shop display, vaulted ceiling softly out of focus, uncluttered lower-center area, no people, no readable text, no logos, shallow depth of field, natural film grain
```

### 06 — Mahalle manavı / market

**06_manav_wide.png**
```
photorealistic 35mm film photograph, vertical 9:16, a small neighborhood greengrocer (manav) storefront on an Istanbul side street in winter evening, wooden crates of tangerines, oranges, pomegranates, leeks and spinach on the sidewalk display, a striped awning, warm fluorescent light from inside, wet pavement, empty with no people, signs blurred and unreadable, open pavement area in the lower-center of the frame, no people, no readable text, no logos, natural film grain
```

**06_manav_close.png**
```
photorealistic 35mm film photograph, vertical 9:16, close-up of wooden produce crates at an Istanbul greengrocer, glossy tangerines with leaves, pomegranates, bunches of parsley, a hand-written price card turned away from the camera, warm light, soft street bokeh behind, uncluttered lower-center area, no people, no readable text, no logos, shallow depth of field, natural film grain
```

### 07 — Beşiktaş iskelesi

**07_besiktas_iskele_wide.png**
```
photorealistic 35mm film photograph, vertical 9:16, the Beşiktaş ferry pier in Istanbul on a winter night, a classic white-and-yellow Bosphorus city ferry docked, seagulls in the air, the Bosphorus water reflecting city lights, the lit Bosphorus Bridge in the distance, wet pier deck, empty with no people, any signage blurred and unreadable, open pier deck area in the lower-center of the frame, no people, no readable text, no logos, natural film grain
```

**07_besiktas_iskele_close.png**
```
photorealistic 35mm film photograph, vertical 9:16, close-up at the Beşiktaş pier at night, a mooring rope and iron bollard, a simit cart's warm lamp glowing out of focus, dark Bosphorus water with reflected lights, a seagull perched on a railing, cold misty air, uncluttered lower-center area, no people, no readable text, no logos, shallow depth of field, natural film grain
```

### 08 — Karlı sokak

**08_karli_sokak_wide.png**
```
photorealistic 35mm film photograph, vertical 9:16, a sloped residential street in an old Istanbul neighborhood covered in fresh snow at night, old wooden and stone houses with warm lit windows, a yellow street lamp casting a glow on falling snowflakes, parked car covered in snow, untouched snow on the cobblestones, empty with no people, open snowy area in the lower-center of the frame, no people, no text, no logos, natural film grain
```

**08_karli_sokak_close.png**
```
photorealistic 35mm film photograph, vertical 9:16, close-up of a snowy Istanbul street at night, snow gathering on a wrought-iron fence and a stray cat's food bowl, warm street-lamp glow with falling snowflakes in bokeh, a lit window softly blurred behind, uncluttered lower-center area, no people, no text, no logos, shallow depth of field, natural film grain
```

---

## 3. Kontrol listesi
Bölüm 001 için **en az** şu dosyalar gerekli:
- `assets/characters/`: `anne_front.png`, `anne_eyebrow_raise.png`, `anne_eye_roll.png`, `anne_finger_wag.png`, `anne_hand_on_heart.png`, `emre_front.png`, `emre_helpless_laugh.png`, `baba_front_deadpan.png`
- `assets/backgrounds/`: `01_salon_wide.png`, `01_salon_close.png`

Kalan mekânlar sonraki bölümler için.
