# Ukrainian language pack for Arcanum Renaissance

The pack translates the interface and the Arcanum campaign, including the tutorial and Woodland House. Voices stay in English; Ukrainian subtitles cover the cinematics and ending slides.

## Install

1. Use the English edition with UAP 2.0.2 and Hotfixes 1.2.0 installed through Renaissance.
2. Open **Game language → Manage languages… → Refresh**. Choose **Українська · Download & select** in **Game language**. The launcher sets UTF-8 automatically.
3. For offline installation, download the ZIP matching your launcher catalogue from [Releases](../../releases). Place it in `modern-ui/language-packs/`, open **Manage languages…** and choose **Import**. On Renaissance 2.6.0 use **Languages**.

With Renaissance 2.6.0 and 2.6.1, use the Modern UI for Cyrillic. If text becomes unreadable after F9, press F9 again.

## Build version 1.0.13

The launcher allows this pack on Renaissance **2.7.4–2.9.9** (inclusive). Earlier builds were tested on **2.6.0 and 2.6.1**. For the **2.6.3 candidate**, Adraenor reported that a local build covered all 1,187 exported interface keys, and the project architect reviewed the new strings. This does not verify in-game behavior on 2.6.3.

For 1.0.5, the independent source review confirmed that all 48 added interface keys from [#11](../../pull/11) are present in the 1,235-key export of [engine commit `281f3b4c`](https://github.com/adraenor/arcanum-modern/commit/281f3b4c524659d568e9fcc7621db0e8c6e62080). Adraenor reported checking all 48 lookups and keyboard settings at 100% and 150% text size on macOS before the version bump. This is not independent in-game acceptance of 1.0.5.

For 1.0.6, [#14](../../pull/14) adds 47 genuinely new HD-files window labels, and [#18](../../pull/18) corrects 45 existing interface descriptions through exact-key replacement. The source build was checked against the exact published 1.0.5 pack; the two held descriptions and all other translations and original notices are unchanged. This is AI-assisted proofreading, not a claim of full native-speaker or campaign acceptance.

For 1.0.7, [#22](../../pull/22) and [#23](../../pull/23) add the HD media and party key labels, [#24](../../pull/24) the current map conversion, and [#26](../../pull/26) party switching and the controller prompts. Six more labels cover the renamed map preparation and button size settings, and the tutorial hint about them no longer names the setting. Older keys stay for older game versions. The pack covers all 1,248 interface keys exported from the engine at this point. This was checked by key comparison, not in the game.

Version 1.0.8 adds Ukrainian subtitles for the cinematics and ending slides (51 files, 262 cues), the shorter combat buttons ([#30](../../pull/30)), the item menu, equipment requirements and gamepad tutorial ([#31](../../pull/31)), and the skill rank labels ([#21](../../pull/21)). The subtitles were translated from the English set in Renaissance with AI assistance and keep its timings. The pack covers all 1,265 interface keys exported from the engine on 2026-12-29. It needs Renaissance 2.7.4 or later, because older launchers reject packs with subtitles; they keep offering 1.0.7.

For 1.0.9, [#33](../../pull/33) adds the two messages shown when the HD download service is overloaded. The pack covers all 1,320 interface keys exported from the engine on 2026-12-30. This was checked by key comparison.

For 1.0.12, the texts of the second page of Options > Graphics are added, from [#28](../../pull/28). Its other rows belong to test builds; released versions ignore them. The pack covers all 1,322 interface keys exported from the engine on 2026-12-30, after that page was added. This was checked by key comparison. The numbers 1.0.10 and 1.0.11 are not used here, because trial packs with them were shared elsewhere.

For 1.0.13, the second page of Options > Graphics gets the names "HD textures" and "HD world", from the rest of [#28](../../pull/28). No released engine uses them yet. All interface keys exported from the engine on 2026-12-30 are still covered. This was checked by key comparison.

Use Python 3.10 or later, the original [1.0.1 ZIP](../../releases/download/v1.0.1/arcanum-uk-1.0.1.zip) and a checkout of [Arcanum Renaissance](https://github.com/adraenor/arcanum-modern).

```sh
python3 build.py arcanum-uk-1.0.1.zip ../arcanum-modern
```

The script checks the original ZIP against its pinned SHA-256, applies `translations/` in a temporary directory and runs the official pack builder. It preserves the original notices. The proofreading layer replaces only 45 existing interface descriptions and one button label, with exact before/after value hashes; it fails on missing, duplicate or changed keys. Other interface rows, including the HD-files additions, are unchanged.

Subtitles are UTF-8 SubRip files in `translations/module/movies/` and `translations/module/sound/speech/slide/`, named after the media they caption.

Run `python3 -B test_proofread.py` for the replacement checks. After exact review and acceptance, publish `dist/arcanum-uk-1.0.13.zip` and `dist/SHA256SUMS.txt` as a new immutable 1.0.13 release, then update the Renaissance catalogue separately. **Do not replace a published ZIP or its checksum.**

## Credits

Translation base: [Arcanum UA by Artem Sylchuk (lu4nik)](https://github.com/lu4nik/arcanum-ua). The Ukrainian adaptation is distributed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). See the notices included in the ZIP. Arcanum Renaissance contributors adapted the text and checked it against the English original, with AI-assisted review. This is not a claim of full native-speaker proofreading.
