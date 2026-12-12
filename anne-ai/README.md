# Anne AI — kurgumtv günlük komedi Shorts serisi

Çok bilmiş, şefkatli ve müdahaleci bir Türk annesi, yapay zekâ asistanı gibi soruları cevaplıyor. Her bölümde Ediz tek bir soru soruyor, Anne AI (Ebru) abartılı bir cevap veriyor. Görsel stil anime. Bölümler birbirinden bağımsız. Hakaret, siyaset, nefret ve küfür yok, sıcak aile mizahı var.

- Format: 9:16, 1080x1920, 30 fps, 25–45 sn.
- Dil: Türkçe.

## Karakterler
| Karakter | Rol | Ses (edge-tts) |
|---|---|---|
| **Ebru** | Anne — Anne AI | tr-TR-EmelNeural, temel ton |
| **Emre** | Baba — sessiz, gazete okur, tek cümle patlatır | tr-TR-AhmetNeural, yavaş ve kalın |
| **Ediz** | Büyük oğul — her bölümde soruyu soran kullanıcı | tr-TR-AhmetNeural, hafif tiz |
| **Ege** | Küçük kardeş — gerektiğinde girer | tr-TR-AhmetNeural, hızlı ve genç |
| **Emel Teyze** | Neşeli, gürültülü teyze | tr-TR-EmelNeural, hızlı ve tiz |
| **Emine Teyze** | Sakin, iğneleyici teyze; "komşunun oğlu" kıyasları | tr-TR-EmelNeural, yavaş ve pes |
| **Furkan Amca** | Gösterişçi amca | tr-TR-AhmetNeural, çok kalın |
| **Enes Amca** | Bilmiş amca | tr-TR-AhmetNeural, hızlı |

Teyze ve amca bölüme göre seçilir (`topics.csv` içindeki `cast` sütunu). Tanımlar, mimik listeleri ve ses ayarları `characters.json` dosyasında.
- Araçlar: **tamamen ücretsiz ve açık kaynak.** Ücretli API ya da abonelik kullanılmıyor.

> Bu klasör, `edegom1/yenidizimolu-turdun` deposunda Türkemon projesinin yanında, kendi başına çalışacak şekilde duruyor. Tüm komutları `anne-ai/` klasörünün içinden çalıştırın.

## Durum
- [x] Proje yapısı, `characters.json`, `scripts/001.json`, `topics.csv`
- [x] Anime görsel prompt'ları: [`docs/image_prompts.md`](docs/image_prompts.md) (`python tools/build_image_prompts.py` ile üretilir)
- [ ] Görsellerin `assets/` altına eklenmesi (elle, ücretsiz bir görsel araçla)
- [ ] Pipeline kodu (`main.py`, `src/`) ve GitHub Actions iş akışı

## Klasör yapısı
```
anne-ai/
  main.py                 # tek komut: python main.py --episode 001
  characters.json         # karakterler: rol, sabit anime tanımı, mimikler, ses + duygu→ses eşlemesi
  locations.json          # İstanbul mekânları (anime arka plan tanımları)
  tools/build_image_prompts.py  # image_prompts.md üreticisi
  topics.csv              # günlük konu havuzu
  scripts/001.json        # bölüm senaryosu (replik, duygu, plan, süre, altyazı)
  docs/image_prompts.md   # elle üretilecek görsellerin prompt'ları
  src/                    # pipeline modülleri
  assets/characters/      # karakter görselleri (elle eklenir)
  assets/backgrounds/     # mekân görselleri (elle eklenir)
  assets/audio/           # üretilmiş müzik ve ortam sesleri
  output/                 # üretilen videolar (commit edilmez)
.github/workflows/anne-ai-daily.yml   # depo kökünde
```

## Kurulum (yerel)
```bash
cd anne-ai
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
sudo apt-get install -y ffmpeg fonts-dejavu-core
cp .env.example .env   # isteğe bağlı; edge-tts için anahtar gerekmez
python main.py --episode 001
```

## Ses
- **Varsayılan motor edge-tts.** Ücretsiz Microsoft nöral Türkçe seslerini kullanır: `tr-TR-EmelNeural`, `tr-TR-AhmetNeural`. Her replikteki duygu etiketi (`[endişeli]`, `[kızgın-ama-sevecen]`, `[dramatik]`, `[alaycı]`, `[gururlu]`) `characters.json` → `emotion_map` üzerinden hız, perde ve ses seviyesine çevrilir.
- Cümleler ayrı ayrı üretilir ve aralarına 150–400 ms rastgele boşluk konur. Ardından hafif oda yankısı, ev ortamı sesi ve −14 LUFS normalizasyon uygulanır.
- **Alternatif adaptörler, varsayılan DEĞİL:**
  - Piper `tr_TR-dfki-medium` ve Coqui XTTS-v2: Türkçe modelleri **ticari olmayan lisanslı.** Para kazanılan bir kanalda kullanmadan önce lisansı kontrol edin.

## Ağız animasyonu
- Varsayılan: GPU gerektirmeyen, ses zarfına (amplitude) bağlı 2D ağız ve yüz animasyonu.
- İsteğe bağlı: yerelde GPU varsa Wav2Lip (`LIPSYNC=wav2lip`).

## GitHub Actions
- `.github/workflows/anne-ai-daily.yml` zamanlanmış (`cron`) ve elle (`workflow_dispatch`) çalışır. Çıktı videoyu **artifact** olarak kaydeder. YouTube'a yükleme elle yapılır.
- **Public depoda** standart GitHub-hosted runner ücretsizdir.
- **Public depoda 60 gün boyunca hiç hareket olmazsa zamanlanmış iş akışları otomatik olarak devre dışı kalır.** Actions sekmesinden yeniden etkinleştirmeniz gerekir.
- Gizli bilgiler yalnızca **GitHub Secrets**'ta ya da yerel `.env` dosyasında durur. `.env` asla commit edilmez.

## YouTube notları
- Açıklamaya "kurgu/parodi" notu otomatik eklenir.
- Yükleme sırasında YouTube Studio'da **"Değiştirilmiş veya sentetik içerik"** bildirimini işaretleyin. Görseller anime tarzında olsa da sesler ve görseller yapay zekâ ile üretiliyor; şeffaflık için bildirimi işaretlemeniz önerilir.

## Lisans
Kod: MIT ([LICENSE](LICENSE)). Görseller, üretildikleri aracın kullanım koşullarına tabidir.
