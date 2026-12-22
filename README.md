# 3DS Patcher

Mercury 3DS 60 FPS patches. USA last updated, Japanese-exclusive English-patched + 0 update.

## Install
1. Copy `luma/` to SD root, merge/replace.
2. Rosalina: Plugin Loader **Enabled**, Clock+L2 on.
3. Auto games: just launch, no cheat enable, no FPS counter.
4. Cheat-needed game: Rosalina > Cheats > enable 60 FPS.

## Auto 60 (25)
Strict-safe:
- Pokemon Alpha Sapphire v1.4 `000400000011C500`
- Yo-kai Blasters White v2.4 `00040000001CEF00`

Experimental (spare save):
- Yo-kai Blasters Red `00040000001CEB00`
- Yo-kai Watch 1 v1.2 `0004000000167700`
- Yo-kai Watch 2 Psychic `00040000001B2700`
- Yo-kai Watch 3 `00040000001D6700` (code v1.2, final v1.3 untested)
- Mario & Luigi Paper Jam `0004000000132700` (world 60, battles 30)
- Metal Gear Solid v1.1 `0004000000081E00` (unstable)
- Bravely Second `000400000017BA00`
- Tales of the Abyss `0004000000061300` (double-speed)
- Terry Wonderland ENG `0004000000074600` (speed-up, never JPN update)
- Dragon Quest Monsters 2 ENG `00040000000CF500` (speed-up)
- Final Fantasy Explorers `000400000016ED00` (faster game)
- Puzzle & Dragons Z+Mario `0004000000137700` (version unstated)
- Bowser's Inside Story v1.2 `00040000001D1400` (delayed apply)
- Dragon Quest VIII `000400000018F100` (faster game)
- Majora's Mask v1.1 `0004000000125500` (delayed)
- Ocarina of Time `0004000000033500` (delayed, softlock risk)
- Hyrule Warriors JPN `000400000017D500` (x2 unstable)
- Sonic Lost World `00040000000C8C00` (double-speed)
- NSMB2 Gold `0004000000137E00` (already 60, redundant)
- Mario 3D Land `0004000000054000` (faster game)
- Kingdom Hearts 3D `000400000008D300` (hold R = 30)
- Luigi's Mansion remake `00040000001D1900` (hold B = 30)
- Yo-kai Busters 2 Sword `00040000001C9400` (auto60 optional, no English then)

## Cheat-needed 60
- Yo-kai Busters 2 Sword English v1.5: enable 60 cheat in Rosalina. English modloader + auto60 cannot both load.

## Warnings
- **Back up your save first** (Checkpoint) before testing any patch. If something breaks, you can restore it.
- **Experimental = not fully tested.** Test on a spare save first, one game at a time. It may crash, glitch, or do nothing.
- **Crash or game won't open?** Delete that game's `luma/plugins/<titleID>/` folder from the SD card, then launch again. The game itself is fine — only the patch is removed.
- **Region and version must match.** These patches are for USA last updated games (Japanese-exclusive games: English-patched, 0 update). Wrong region/version = patch does nothing or crashes.
- **Never install the Japanese update** on Terry / Dragon Quest Monsters 2 English copies. It overwrites the English and breaks the patch.
- **Double-speed / faster-game patches are not true 60 FPS.** The whole game runs fast. They are marked in the list above.
- **Busters 2:** English modloader and auto-60 plugin cannot both load (one plugin per game). English on = enable the 60 cheat yourself. Auto-60 on = no English.
- Turn on **Clock+L2** (Rosalina) for best speed. Some games still drop frames — 60 FPS patch does not make a slow game perfect.
- No ROMs, no translation romfs, no dumps in this repo. Patch files only.
- Cheat fallback files (if a plugin does not work): `patches/<titleID>/cheats.txt` — copy to `luma/titles/<titleID>/cheats.txt` and enable in Rosalina > Cheats.
