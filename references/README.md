# Ücretsiz açık kaynak üretim rehberleri

Bu dizin kaynak projelerin kopyalarını barındırmaz. Kaynaklar çevrimiçi okunur; Türkemon için yalnızca genel promptlama yöntemleri uygulanır. Kaynakların karakterleri, görselleri, örnek hikâyeleri veya marka unsurları kullanılmaz.

## Kaynak envanteri

| Kaynak | Doğrulanan dosya | Lisans / kullanım notu | Bu projede kullanım |
|---|---|---|---|
| [openai/codex](https://github.com/openai/codex) | [imagegen/SKILL.md](https://github.com/openai/codex/blob/main/codex-rs/skills/src/assets/samples/imagegen/SKILL.md), [LICENSE.txt](https://github.com/openai/codex/blob/main/codex-rs/skills/src/assets/samples/imagegen/LICENSE.txt) | Apache-2.0. Skill dosyasının yanında lisans metni bulunuyor. | Somut sahne/özne/kompozisyon/ışık/kısıt tanımları; üretim sonrası görsel kontrolü ve küçük, hedefli revizyonlar. |
| [pimenov/codex-image-prompting-skill](https://github.com/pimenov/codex-image-prompting-skill) | [SKILL.md](https://github.com/pimenov/codex-image-prompting-skill/blob/main/skills/codex-image-prompting/SKILL.md), [LICENSE](https://github.com/pimenov/codex-image-prompting-skill/blob/main/LICENSE), [NOTICE.md](https://github.com/pimenov/codex-image-prompting-skill/blob/main/NOTICE.md) | MIT. Lisans, kopyalanan önemli bölümlerde telif/izin ve NOTICE atfını korumayı ister. Bu repoda kaynak metin kopyalanmadı. | Tasarım brief'ini netleştirme, kompozisyon ve metin/kısıtların önceden belirlenmesi. Kullanıcının sabit prompt sırası korunur. |
| [LittleCrafter/ai-coding-docs](https://github.com/LittleCrafter/ai-coding-docs) | [docs/codex-cli/image-generation.md](https://github.com/LittleCrafter/ai-coding-docs/blob/main/docs/codex-cli/image-generation.md), [docs/codex-cli/SOURCE.md](https://github.com/LittleCrafter/ai-coding-docs/blob/main/docs/codex-cli/SOURCE.md), [LICENSE](https://github.com/LittleCrafter/ai-coding-docs/blob/main/LICENSE) | Repo lisansı MIT'tir; kendi LICENSE dosyası bunun `docs/` altındaki aynalanmış belgelere uygulanmadığını açıkça söyler. İlgili `SOURCE.md`, bu Codex belgesinin OpenAI kaynaklarından alındığını ve Apache-2.0 altında olduğunu bildirir. Belge kopyalanmadı. | Kısa/net prompt, yönlü ışık, açık dışlamalar ve tek seferde tek değişkenle revizyon ilkeleri. |

**Ücretsiz erişim kapsamı:** Bu depoları okumak ve belirtilen lisans koşullarıyla kullanmak ücretsizdir. Harici görsel/ses üretim servisleri kendi kota, lisans ve ücretlerine tabidir; bu kaynak depoları üretim kredisi sağlamaz.

## Uygulama
Türkemon'da kullanılan kısa çalışma özeti için [PROMPT_APPLICATION.md](PROMPT_APPLICATION.md) dosyasına bakın. Sıkı prompt sırası ve telif kısıtları her durumda ana üretim promptunun kurallarına tabidir.
