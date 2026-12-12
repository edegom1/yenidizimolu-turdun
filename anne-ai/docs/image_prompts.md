# Anne AI — Görsel Prompt'ları (anime)

> Bu dosya `python tools/build_image_prompts.py` ile `characters.json` ve `locations.json` dosyalarından üretilir. Elle düzenlemeyin; kaynak dosyaları değiştirip yeniden üretin.

Görselleri ücretsiz bir araçta elle üretin: Bing Image Creator, Google ImageFX/Gemini, Leonardo ücretsiz planı ya da yerelde Stable Diffusion/Flux (ör. bir anime checkpoint'i). Sonra dosyaları aşağıdaki adlarla `assets/` altına koyun. **Görseller yerinde olmadan video adımları çalışmaz.** Eksik dosya varsa pipeline net bir hata verip durur.

## Kurallar
- Her prompt'u **olduğu gibi** kopyalayın. Karakter tanım cümleleri `characters.json` içindeki `anchor_en` ile birebir aynı; tutarlılık bu sayede sağlanır.
- Format: **dikey 9:16**, mümkünse 1080x1920 veya daha büyük.
- Karakter görselleri düz açık gri fonda. Böylece arka plan ücretsiz `rembg` ile kolayca temizlenir. Şeffaf PNG verirseniz daha da iyi.
- Aynı karakterin tüm mimiklerini **aynı seed** ile ya da önce `_nötr` görselini üretip onu karakter referansı olarak vererek üretin.
- Negatif prompt destekleniyorsa: `photorealistic, photo, 3d render, text, watermark, logo, signature, extra fingers, deformed hands, extra limbs, multiple characters, blurry, oversaturated`
- Dosya adı biçimi: `<karakter>_<mimik>.png` (ör. `ebru_endişeli.png`). Türkçe karakterli adlar kullanılabilir; pipeline ASCII karşılıklarını da (ör. `ebru_endiseli.png`) kabul edecek.

## Bölüm 001 için gereken dosyalar

`assets/characters/`: `ediz_umutlu.png`, `ebru_endişeli.png`, `ebru_alaycı.png`, `ebru_kızgın.png`, `ebru_gururlu.png`, `ebru_dramatik.png`, `emre_ciddi.png`, `ediz_çaresiz.png`, `ediz_şaşkın.png`

`assets/backgrounds/`: `01_salon_wide.png`, `01_salon_close.png`

---

## 1. Karakterler → `assets/characters/`

### Anne

#### Anne (Ebru) — Anne AI — çok bilmiş, şefkatli, müdahaleci Türk annesi asistan. Her soruyu yemek, hırka ve komşuya bağlar.

**ebru_nötr.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Ebru, a 55-year-old Turkish mother drawn in anime style, round soft face, shoulder-length wavy chestnut-auburn hair gathered in a loose low bun with a few silver strands, thick expressive eyebrows, big warm amber-brown eyes, faint smile lines and a dimple on her left cheek, wearing a burgundy and dark-green patterned knitted cardigan over a cream floral blouse, a thin gold chain necklace. Expression and pose: warm caring smile, hands folded at her waist, looking straight at the viewer.
```

**ebru_endişeli.png** ⭐ Bölüm 001
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Ebru, a 55-year-old Turkish mother drawn in anime style, round soft face, shoulder-length wavy chestnut-auburn hair gathered in a loose low bun with a few silver strands, thick expressive eyebrows, big warm amber-brown eyes, faint smile lines and a dimple on her left cheek, wearing a burgundy and dark-green patterned knitted cardigan over a cream floral blouse, a thin gold chain necklace. Expression and pose: worried frown, eyebrows pinched upward, one hand on her cheek, leaning slightly forward.
```

**ebru_şüpheci.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Ebru, a 55-year-old Turkish mother drawn in anime style, round soft face, shoulder-length wavy chestnut-auburn hair gathered in a loose low bun with a few silver strands, thick expressive eyebrows, big warm amber-brown eyes, faint smile lines and a dimple on her left cheek, wearing a burgundy and dark-green patterned knitted cardigan over a cream floral blouse, a thin gold chain necklace. Expression and pose: one eyebrow raised high in exaggerated suspicion, lips pressed together, head tilted forward as if saying "really?".
```

**ebru_alaycı.png** ⭐ Bölüm 001
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Ebru, a 55-year-old Turkish mother drawn in anime style, round soft face, shoulder-length wavy chestnut-auburn hair gathered in a loose low bun with a few silver strands, thick expressive eyebrows, big warm amber-brown eyes, faint smile lines and a dimple on her left cheek, wearing a burgundy and dark-green patterned knitted cardigan over a cream floral blouse, a thin gold chain necklace. Expression and pose: rolling her eyes upward with an exasperated half-smile, head turned slightly aside, one hand lifted palm-up as if saying "I knew it".
```

**ebru_kızgın.png** ⭐ Bölüm 001
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Ebru, a 55-year-old Turkish mother drawn in anime style, round soft face, shoulder-length wavy chestnut-auburn hair gathered in a loose low bun with a few silver strands, thick expressive eyebrows, big warm amber-brown eyes, faint smile lines and a dimple on her left cheek, wearing a burgundy and dark-green patterned knitted cardigan over a cream floral blouse, a thin gold chain necklace. Expression and pose: wagging her right index finger toward the viewer, frowning eyebrows but loving eyes, mouth open mid-sentence, scolding-but-affectionate.
```

**ebru_dramatik.png** ⭐ Bölüm 001
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Ebru, a 55-year-old Turkish mother drawn in anime style, round soft face, shoulder-length wavy chestnut-auburn hair gathered in a loose low bun with a few silver strands, thick expressive eyebrows, big warm amber-brown eyes, faint smile lines and a dimple on her left cheek, wearing a burgundy and dark-green patterned knitted cardigan over a cream floral blouse, a thin gold chain necklace. Expression and pose: right hand pressed flat on her heart, eyes half-closed and glistening with comic anime tears, eyebrows lifted in the middle, theatrical wounded-mother sigh.
```

**ebru_gururlu.png** ⭐ Bölüm 001
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Ebru, a 55-year-old Turkish mother drawn in anime style, round soft face, shoulder-length wavy chestnut-auburn hair gathered in a loose low bun with a few silver strands, thick expressive eyebrows, big warm amber-brown eyes, faint smile lines and a dimple on her left cheek, wearing a burgundy and dark-green patterned knitted cardigan over a cream floral blouse, a thin gold chain necklace. Expression and pose: proud beaming smile, chin up, hands on her hips, small anime sparkle effect beside her face.
```

### Baba

#### Baba (Emre) — Baba. Sessizdir, gazete okur; bölüm başına en fazla tek cümle patlatır (punchline).

**emre_nötr.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Emre, a 60-year-old Turkish father drawn in anime style, bald crown with short neat grey hair on the sides, thick grey mustache, small rectangular reading glasses pushed down his nose, calm heavy-lidded eyes, wearing a navy-blue knitted vest over a light-blue checked shirt, a folded newspaper. Expression and pose: sitting calmly reading an open newspaper, eyes on the page, completely uninterested.
```

**emre_ciddi.png** ⭐ Bölüm 001
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Emre, a 60-year-old Turkish father drawn in anime style, bald crown with short neat grey hair on the sides, thick grey mustache, small rectangular reading glasses pushed down his nose, calm heavy-lidded eyes, wearing a navy-blue knitted vest over a light-blue checked shirt, a folded newspaper. Expression and pose: lowering the newspaper and looking over his glasses at the viewer with a perfectly straight deadpan face.
```

**emre_sırıtış.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Emre, a 60-year-old Turkish father drawn in anime style, bald crown with short neat grey hair on the sides, thick grey mustache, small rectangular reading glasses pushed down his nose, calm heavy-lidded eyes, wearing a navy-blue knitted vest over a light-blue checked shirt, a folded newspaper. Expression and pose: rare tiny sly smirk under the mustache, one eyebrow slightly up, newspaper folded under his arm.
```

### Çocuklar

#### Ediz (soruyu soran) — Genç yetişkin büyük oğul. Her bölümde Anne AI'a soruyu soran kullanıcıdır.

**ediz_nötr.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Ediz, a 27-year-old Turkish young man drawn in anime style, messy short black hair, light stubble shadow on his jaw, tired dark-brown eyes with soft under-eye shadows, lean face, wearing a charcoal-grey hooded sweatshirt, holding a smartphone. Expression and pose: relaxed neutral face, looking down at his smartphone.
```

**ediz_umutlu.png** ⭐ Bölüm 001
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Ediz, a 27-year-old Turkish young man drawn in anime style, messy short black hair, light stubble shadow on his jaw, tired dark-brown eyes with soft under-eye shadows, lean face, wearing a charcoal-grey hooded sweatshirt, holding a smartphone. Expression and pose: hopeful hesitant smile, holding the smartphone near his chest as if asking it a question, eyes looking up.
```

**ediz_şaşkın.png** ⭐ Bölüm 001
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Ediz, a 27-year-old Turkish young man drawn in anime style, messy short black hair, light stubble shadow on his jaw, tired dark-brown eyes with soft under-eye shadows, lean face, wearing a charcoal-grey hooded sweatshirt, holding a smartphone. Expression and pose: wide shocked anime eyes, mouth slightly open, small sweat drop on his temple.
```

**ediz_çaresiz.png** ⭐ Bölüm 001
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Ediz, a 27-year-old Turkish young man drawn in anime style, messy short black hair, light stubble shadow on his jaw, tired dark-brown eyes with soft under-eye shadows, lean face, wearing a charcoal-grey hooded sweatshirt, holding a smartphone. Expression and pose: helpless defeated laugh, eyes squeezed shut, head tilted back slightly, one hand rubbing the back of his neck.
```

**ediz_bıkkın.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Ediz, a 27-year-old Turkish young man drawn in anime style, messy short black hair, light stubble shadow on his jaw, tired dark-brown eyes with soft under-eye shadows, lean face, wearing a charcoal-grey hooded sweatshirt, holding a smartphone. Expression and pose: facepalm with his right hand over his eyes, tired grin, shoulders slumped.
```

#### Ege (kardeş) — Küçük kardeş, üniversite öğrencisi. Gerektiğinde girer; Ediz'e takılır, annenin tarafını tutar.

**ege_nötr.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Ege, a 19-year-old Turkish university student drawn in anime style, fluffy copper-orange hair with a short side part and one upright cowlick, clean-shaven youthful face, bright hazel eyes, light freckles across his nose, wearing a mustard-yellow varsity jacket over a white t-shirt, white wireless earbuds. Expression and pose: easygoing face, one earbud out, looking at the viewer.
```

**ege_neşeli.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Ege, a 19-year-old Turkish university student drawn in anime style, fluffy copper-orange hair with a short side part and one upright cowlick, clean-shaven youthful face, bright hazel eyes, light freckles across his nose, wearing a mustard-yellow varsity jacket over a white t-shirt, white wireless earbuds. Expression and pose: big cheerful open-mouth grin, giving a thumbs-up.
```

**ege_şaşkın.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Ege, a 19-year-old Turkish university student drawn in anime style, fluffy copper-orange hair with a short side part and one upright cowlick, clean-shaven youthful face, bright hazel eyes, light freckles across his nose, wearing a mustard-yellow varsity jacket over a white t-shirt, white wireless earbuds. Expression and pose: startled face, eyebrows shot up, both hands raised.
```

**ege_sinsi.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Ege, a 19-year-old Turkish university student drawn in anime style, fluffy copper-orange hair with a short side part and one upright cowlick, clean-shaven youthful face, bright hazel eyes, light freckles across his nose, wearing a mustard-yellow varsity jacket over a white t-shirt, white wireless earbuds. Expression and pose: teasing sly grin, eyes narrowed, hand half-covering his mouth as if about to tattle.
```

### Teyzeler (bölüme göre biri)

#### Emel Teyze — Neşeli, gürültülü teyze. Kapıdan girer, telefonla arar, her şeye karışır.

**emel_nötr.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Emel, a 52-year-old cheerful Turkish aunt drawn in anime style, plump round face, big voluminous curly bleached-blonde hair, bright fuchsia lipstick, large gold hoop earrings, rosy cheeks, wearing a leopard-print blouse with a black cardigan. Expression and pose: friendly wide smile, waving one hand.
```

**emel_heyecanlı.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Emel, a 52-year-old cheerful Turkish aunt drawn in anime style, plump round face, big voluminous curly bleached-blonde hair, bright fuchsia lipstick, large gold hoop earrings, rosy cheeks, wearing a leopard-print blouse with a black cardigan. Expression and pose: excited squeal face, both hands clasped by her cheek, sparkling eyes.
```

**emel_meraklı.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Emel, a 52-year-old cheerful Turkish aunt drawn in anime style, plump round face, big voluminous curly bleached-blonde hair, bright fuchsia lipstick, large gold hoop earrings, rosy cheeks, wearing a leopard-print blouse with a black cardigan. Expression and pose: nosy curious look, holding a smartphone to her ear, eyes darting sideways.
```

**emel_şaşkın.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Emel, a 52-year-old cheerful Turkish aunt drawn in anime style, plump round face, big voluminous curly bleached-blonde hair, bright fuchsia lipstick, large gold hoop earrings, rosy cheeks, wearing a leopard-print blouse with a black cardigan. Expression and pose: dramatic gasp, hand over her open mouth, eyes wide.
```

#### Emine Teyze — Sakin ama iğneleyici teyze. Oğluyla övünür; 'komşunun oğlu' kıyaslamalarının kaynağı.

**emine_nötr.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Emine, a 60-year-old composed Turkish aunt drawn in anime style, tall and slim, narrow face with sharp thin eyebrows, a light-blue floral headscarf loosely tied under the chin, thin rimless glasses on a beaded chain, calm knowing eyes, wearing a lavender knitted cardigan over a long beige dress. Expression and pose: polite thin smile, hands folded in front.
```

**emine_övünen.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Emine, a 60-year-old composed Turkish aunt drawn in anime style, tall and slim, narrow face with sharp thin eyebrows, a light-blue floral headscarf loosely tied under the chin, thin rimless glasses on a beaded chain, calm knowing eyes, wearing a lavender knitted cardigan over a long beige dress. Expression and pose: smug proud smile, eyes closed, one hand raised as if presenting her son's achievements.
```

**emine_dedikodu.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Emine, a 60-year-old composed Turkish aunt drawn in anime style, tall and slim, narrow face with sharp thin eyebrows, a light-blue floral headscarf loosely tied under the chin, thin rimless glasses on a beaded chain, calm knowing eyes, wearing a lavender knitted cardigan over a long beige dress. Expression and pose: leaning in, hand cupped beside her mouth, whispering a secret with raised eyebrows.
```

**emine_şüpheci.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Emine, a 60-year-old composed Turkish aunt drawn in anime style, tall and slim, narrow face with sharp thin eyebrows, a light-blue floral headscarf loosely tied under the chin, thin rimless glasses on a beaded chain, calm knowing eyes, wearing a lavender knitted cardigan over a long beige dress. Expression and pose: looking over her glasses with one sharp eyebrow raised, lips pursed.
```

### Amcalar (bölüme göre biri)

#### Furkan Amca — Gösterişçi amca. Oğlunu, arabasını ve iş bağlantılarını anlatır.

**furkan_nötr.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Furkan, a 58-year-old Turkish uncle drawn in anime style, big broad build, slicked-back thick black hair with grey temples, full well-groomed salt-and-pepper beard, confident grin, wearing a brown leather jacket over a black turtleneck, a gold signet ring, car keys in hand. Expression and pose: confident relaxed grin, jingling car keys.
```

**furkan_övünen.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Furkan, a 58-year-old Turkish uncle drawn in anime style, big broad build, slicked-back thick black hair with grey temples, full well-groomed salt-and-pepper beard, confident grin, wearing a brown leather jacket over a black turtleneck, a gold signet ring, car keys in hand. Expression and pose: puffed-out chest, thumb pointing at himself, boastful laugh.
```

**furkan_kahkaha.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Furkan, a 58-year-old Turkish uncle drawn in anime style, big broad build, slicked-back thick black hair with grey temples, full well-groomed salt-and-pepper beard, confident grin, wearing a brown leather jacket over a black turtleneck, a gold signet ring, car keys in hand. Expression and pose: big hearty laugh, head thrown back, hand on his belly.
```

**furkan_şaşkın.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Furkan, a 58-year-old Turkish uncle drawn in anime style, big broad build, slicked-back thick black hair with grey temples, full well-groomed salt-and-pepper beard, confident grin, wearing a brown leather jacket over a black turtleneck, a gold signet ring, car keys in hand. Expression and pose: eyebrows shot up, mouth in a surprised O, keys frozen mid-air.
```

#### Enes Amca — Bilmiş amca. Her konuda tavsiyesi vardır; balık tutar, internetten haber okur.

**enes_nötr.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Enes, a 50-year-old Turkish uncle drawn in anime style, thin wiry build, short curly salt-and-pepper hair under a grey flat cap, thin pencil mustache, round tortoiseshell glasses, lively narrow eyes, wearing an olive-green fishing vest over a red plaid flannel shirt. Expression and pose: friendly half-smile, hands in vest pockets.
```

**enes_bilmiş.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Enes, a 50-year-old Turkish uncle drawn in anime style, thin wiry build, short curly salt-and-pepper hair under a grey flat cap, thin pencil mustache, round tortoiseshell glasses, lively narrow eyes, wearing an olive-green fishing vest over a red plaid flannel shirt. Expression and pose: know-it-all face, index finger raised as if lecturing, eyes closed confidently.
```

**enes_şaşkın.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Enes, a 50-year-old Turkish uncle drawn in anime style, thin wiry build, short curly salt-and-pepper hair under a grey flat cap, thin pencil mustache, round tortoiseshell glasses, lively narrow eyes, wearing an olive-green fishing vest over a red plaid flannel shirt. Expression and pose: glasses slipping down his nose, mouth open in surprise.
```

**enes_kahkaha.png**
```
high-quality modern anime illustration, slice-of-life anime film style, clean confident lineart, soft cel shading, warm gentle lighting, expressive face, consistent character design, plain light warm-grey background, vertical 9:16 framing, waist-up, single character, no text, no watermark. Subject: Enes, a 50-year-old Turkish uncle drawn in anime style, thin wiry build, short curly salt-and-pepper hair under a grey flat cap, thin pencil mustache, round tortoiseshell glasses, lively narrow eyes, wearing an olive-green fishing vest over a red plaid flannel shirt. Expression and pose: wheezing laugh, slapping his knee.
```

---

## 2. Mekânlar → `assets/backgrounds/`

### 01_salon — Kadıköy apartman salonu (yılbaşı)

**01_salon_wide.png** ⭐ Bölüm 001
```
anime background art, detailed hand-painted slice-of-life anime film background, soft painterly lighting, rich atmosphere, vertical 9:16, empty open space in the lower-center third of the frame for characters, no people, no characters, no readable text, no logos, no watermark, interior of a cozy middle-class apartment living room in Kadıköy, Istanbul on New Year's Eve, evening, warm lamp light and colorful string lights on a small decorated pine tree in the corner, beige corner sofa with crocheted lace doilies, wooden coffee table with a bowl of tangerines, mixed nuts and tulip-shaped Turkish tea glasses, a TV softly glowing on a sideboard, patterned Turkish rug, framed family photos, lace curtains over a window with night city lights
```

**01_salon_close.png** ⭐ Bölüm 001
```
anime background art, detailed hand-painted slice-of-life anime film background, soft painterly lighting, rich atmosphere, vertical 9:16, empty open space in the lower-center third of the frame for characters, no people, no characters, no readable text, no logos, no watermark, close view of the corner of a cozy Kadıköy apartment living room on New Year's Eve, beige sofa with a crocheted lace doily and a knitted throw blanket, side table with a peeled tangerine and a steaming tulip-shaped tea glass, warm bokeh of colorful string lights, TV glow on the wall
```

### 02_mutfak — Mutfak masası

**02_mutfak_wide.png**
```
anime background art, detailed hand-painted slice-of-life anime film background, soft painterly lighting, rich atmosphere, vertical 9:16, empty open space in the lower-center third of the frame for characters, no people, no characters, no readable text, no logos, no watermark, a lived-in Turkish apartment kitchen on a winter evening, small wooden table with a floral oilcloth, a pot of stuffed grape leaves on the stove, a steaming double teapot on the burner, jars of pickles and spices on open shelves, a wall calendar, steamed-up window with night city lights
```

**02_mutfak_close.png**
```
anime background art, detailed hand-painted slice-of-life anime film background, soft painterly lighting, rich atmosphere, vertical 9:16, empty open space in the lower-center third of the frame for characters, no people, no characters, no readable text, no logos, no watermark, close view of a Turkish kitchen table in the evening, floral oilcloth, a plate piled with stuffed grape leaves, a bowl of lentil soup with a lemon wedge, bread basket, tulip-shaped tea glasses, rising steam, softly blurred shelves behind
```

### 03_istiklal — İstiklal Caddesi, yılbaşı gecesi

**03_istiklal_wide.png**
```
anime background art, detailed hand-painted slice-of-life anime film background, soft painterly lighting, rich atmosphere, vertical 9:16, empty open space in the lower-center third of the frame for characters, no people, no characters, no readable text, no logos, no watermark, İstiklal Avenue in Beyoğlu, Istanbul on New Year's Eve night, historic 19th-century facades, strings of warm festive lights across the street, red nostalgic tram rails on wet cobblestones reflecting the lights, light drizzle, cold blue night with warm highlights
```

**03_istiklal_close.png**
```
anime background art, detailed hand-painted slice-of-life anime film background, soft painterly lighting, rich atmosphere, vertical 9:16, empty open space in the lower-center third of the frame for characters, no people, no characters, no readable text, no logos, no watermark, close detail on İstiklal Avenue at night, wet cobblestones and a glistening tram rail, out-of-focus festive lights and a historic stone facade, a closed shop shutter, misty cold air
```

### 04_galata_balkon — Galata Kulesi manzaralı balkon

**04_galata_balkon_wide.png**
```
anime background art, detailed hand-painted slice-of-life anime film background, soft painterly lighting, rich atmosphere, vertical 9:16, empty open space in the lower-center third of the frame for characters, no people, no characters, no readable text, no logos, no watermark, a small old Istanbul apartment balcony with a wrought-iron railing on a winter night, potted geraniums and a folded chair, view over terracotta rooftops toward the illuminated Galata Tower, faint New Year fireworks in the distant sky
```

**04_galata_balkon_close.png**
```
anime background art, detailed hand-painted slice-of-life anime film background, soft painterly lighting, rich atmosphere, vertical 9:16, empty open space in the lower-center third of the frame for characters, no people, no characters, no readable text, no logos, no watermark, close view of a wrought-iron balcony railing in Istanbul at night, a steaming tea glass on the ledge, Galata Tower glowing softly in the background, a few distant firework sparks, night mist
```

### 05_kapalicarsi — Kapalıçarşı

**05_kapalicarsi_wide.png**
```
anime background art, detailed hand-painted slice-of-life anime film background, soft painterly lighting, rich atmosphere, vertical 9:16, empty open space in the lower-center third of the frame for characters, no people, no characters, no readable text, no logos, no watermark, the ornate Ottoman stone gate of the Grand Bazaar in Istanbul on a winter evening, hanging lanterns glowing warm, painted vaulted ceiling visible through the arch, wet stone pavement
```

**05_kapalicarsi_close.png**
```
anime background art, detailed hand-painted slice-of-life anime film background, soft painterly lighting, rich atmosphere, vertical 9:16, empty open space in the lower-center third of the frame for characters, no people, no characters, no readable text, no logos, no watermark, close view inside the Grand Bazaar of Istanbul, clusters of colorful mosaic glass lamps glowing, stacks of patterned ceramic bowls and woven textiles on a shop display, vaulted ceiling softly blurred
```

### 06_manav — Mahalle manavı

**06_manav_wide.png**
```
anime background art, detailed hand-painted slice-of-life anime film background, soft painterly lighting, rich atmosphere, vertical 9:16, empty open space in the lower-center third of the frame for characters, no people, no characters, no readable text, no logos, no watermark, a small neighborhood greengrocer storefront on an Istanbul side street on a winter evening, wooden crates of tangerines, oranges, pomegranates, leeks and spinach on the sidewalk, a striped awning, warm light from inside, wet pavement
```

**06_manav_close.png**
```
anime background art, detailed hand-painted slice-of-life anime film background, soft painterly lighting, rich atmosphere, vertical 9:16, empty open space in the lower-center third of the frame for characters, no people, no characters, no readable text, no logos, no watermark, close view of wooden produce crates at an Istanbul greengrocer, glossy tangerines with leaves, pomegranates, bunches of parsley, a blank price card, warm light, soft street bokeh
```

### 07_besiktas_iskele — Beşiktaş iskelesi

**07_besiktas_iskele_wide.png**
```
anime background art, detailed hand-painted slice-of-life anime film background, soft painterly lighting, rich atmosphere, vertical 9:16, empty open space in the lower-center third of the frame for characters, no people, no characters, no readable text, no logos, no watermark, the Beşiktaş ferry pier in Istanbul on a winter night, a classic white-and-yellow Bosphorus city ferry docked, seagulls in the air, Bosphorus water reflecting city lights, the lit Bosphorus Bridge in the distance, wet pier deck
```

**07_besiktas_iskele_close.png**
```
anime background art, detailed hand-painted slice-of-life anime film background, soft painterly lighting, rich atmosphere, vertical 9:16, empty open space in the lower-center third of the frame for characters, no people, no characters, no readable text, no logos, no watermark, close view at the Beşiktaş pier at night, a mooring rope and iron bollard, the warm lamp of a simit cart glowing out of focus, dark water with reflected lights, a seagull on a railing
```

### 08_karli_sokak — Karlı sokak

**08_karli_sokak_wide.png**
```
anime background art, detailed hand-painted slice-of-life anime film background, soft painterly lighting, rich atmosphere, vertical 9:16, empty open space in the lower-center third of the frame for characters, no people, no characters, no readable text, no logos, no watermark, a sloped residential street in an old Istanbul neighborhood covered in fresh snow at night, old wooden and stone houses with warm lit windows, a yellow street lamp glowing on falling snowflakes, a snow-covered parked car, untouched snow on cobblestones
```

**08_karli_sokak_close.png**
```
anime background art, detailed hand-painted slice-of-life anime film background, soft painterly lighting, rich atmosphere, vertical 9:16, empty open space in the lower-center third of the frame for characters, no people, no characters, no readable text, no logos, no watermark, close view of a snowy Istanbul street at night, snow on a wrought-iron fence and a stray cat's food bowl, warm street-lamp glow with falling snowflakes, a lit window softly blurred behind
```
