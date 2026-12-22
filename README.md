# 3DS Patcher

Mercury 3DS 60 FPS patches for USA games on their last update. 60 FPS turns on by itself when the game starts: no cheat menu, no FPS counter.

## Install
Back up your saves first.

**With the installer app (easiest).** Get [`usa-auto60-installer.3dsx`](usa-auto60-installer.3dsx) onto the 3DS in one of two ways, then press A in the app:
- Copy it to the `3ds` folder on your SD card and open it from the Homebrew Launcher.
- Or open the Homebrew Launcher, press Y, and run `3dslink usa-auto60-installer.3dsx` on a computer on the same Wi-Fi.

The app copies every patch, moves old patches for those games to `/3ds/usa60-backup`, turns the Plugin Loader on, and tells you if a downloaded game is missing the update its patch needs.

**By hand.**
1. Copy the `luma/` folder to the root of your SD card. Choose merge and replace.
2. Each folder in `luma/plugins/` must hold only one `.3gx` file. Luma loads the first one it finds.
3. Fire Emblem Awakening, Fates and Echoes, and Mystery Dungeon Gates: delete any old `code.ips` in `luma/titles/<title ID>/`. The old patch and the new plugin must not run together.
4. In Rosalina (L + Down + Select), set **Plugin Loader** to **Enabled**.

**Both ways.**
- Hold Select while turning the 3DS on and turn on **Enable game patching**. Sonic Generations and Project X Zone need it.
- New 3DS only: in Rosalina > New 3DS menu, turn on **Clock + L2**. Without it most of these games cannot reach 60.

**Did it work?** The screen flashes for a moment when a plugin loads. Then press Select in the game: a menu named "Auto 60 FPS" opens. If it opens but the game is still at 30, your game version does not match the patch.

**Game crashes?** Delete that game's folder in `luma/plugins/` or `luma/titles/`. The game goes back to normal and your save stays.

## What to expect
No patch can make the 3DS faster. A heavy game still drops below 60 in busy scenes. None of these builds has been tested on a console yet.

"Fast" means the game itself also runs faster, up to double speed, because its timing is tied to the frame rate.

| Game | Title ID | What to expect |
|---|---|---|
| Pokemon Alpha Sapphire v1.4 | `000400000011C500` | Normal speed |
| Yo-kai Watch Blasters White v2.4 | `00040000001CEF00` | Normal speed |
| Yo-kai Watch Blasters Red v2.4 | `00040000001CEB00` | Normal speed |
| Yo-kai Watch 1 v1.2 | `0004000000167700` | Some glitches or tearing |
| Yo-kai Watch 2 Psychic Specters | `00040000001B2700` | Speed not confirmed |
| Yo-kai Watch 3 | `00040000001D6700` | Code made for v1.2, not checked on v1.3 |
| Mario & Luigi Paper Jam | `0004000000132700` | World 60, battles stay 30 |
| Bowser's Inside Story v1.2 | `00040000001D1400` | Normal speed, starts after about 10 seconds. Can block a path in Dimble Woods |
| Kingdom Hearts 3D | `000400000008D300` | Normal speed. Hold R for 30 |
| Luigi's Mansion | `00040000001D1900` | Normal speed, fast cutscenes. Hold B for 30 |
| Bravely Second | `000400000017BA00` | Speed not confirmed, crashes reported |
| Puzzle & Dragons Z + Mario | `0004000000137700` | Dungeons normal, overworld fast |
| Fire Emblem Echoes v1.1 | `00040000001B4000` | About 45 in dungeons, 50 to 55 in battle. Hold R for 30 |
| Fire Emblem Awakening | `00040000000A0500` | Fast, 55 to 60 with drops to 42. Hold R for 30 |
| Fire Emblem Fates Special Edition | `0004000000179800` | Fast, 55 to 60. Hold R for 30 |
| Metal Gear Solid 3D v1.1 | `0004000000081E00` | Too heavy for 60: slows down |
| Majora's Mask 3D v1.1 | `0004000000125500` | Double speed, often drops to 30. Starts after about 10 seconds |
| Dragon Quest VIII v1.0 | `000400000018F100` | Fast, about 45 to 50 |
| Final Fantasy Explorers | `000400000016ED00` | Fast, does not always work |
| Tales of the Abyss | `0004000000061300` | Double speed |
| Sonic Lost World | `00040000000C8C00` | Double speed |
| Super Mario 3D Land | `0004000000054000` | Fast |
| Pokemon Mystery Dungeon Gates | `00040000000BA800` | May do nothing: the code was only seen working on an emulator |
| Sonic Generations | `0004000000062300` | Should be normal speed (`code.ips`) |
| Project X Zone | `00040000000C6400` | Should be normal speed (`code.ips`) |

New Super Mario Bros. 2 Gold already runs at 60, so it has no patch. If you have the old one, delete `luma/plugins/0004000000137E00/`.

## Optional folders
Copy the `luma/` folder inside one of these only if you want it.
- `OPTIONAL-risky/`: Ocarina of Time 3D. The code's region is not known. It can freeze the game or damage a save.
- `OPTIONAL-japan-only/`: Dragon Quest Monsters Terry's Wonderland (English), Dragon Quest Monsters 2 (English, v1.0), Hyrule Warriors Legends v1.6 (Japanese copy).
- `OPTIONAL-japan-only-Busters2-no-English/`: Yo-kai Watch Busters 2 Sword v1.5. This replaces the English mod loader, so the game goes back to Japanese. To keep English, leave this out and use `patches/00040000001C9400/cheats.txt`.

## No 60 FPS code found
Captain Toad, The Sims 3, Paper Mario Sticker Star, Chibi-Robo Zip Lash, Project X Zone 2, Dragon Quest VII, 7th Dragon III, Mario & Luigi Dream Team, Pokemon Super Mystery Dungeon. Making one needs the game's own `code.bin`.

## Notes
- This repo has patch files only. No ROMs, translation files or game dumps.
- Cheat files to turn on by hand are in `patches/<title ID>/cheats.txt`. Copy one to `luma/titles/<title ID>/cheats.txt`.
- `python3 tools/check_plugins.py` checks that Luma will accept every plugin.
- To build the installer, install devkitPro's 3DS tools and run `make` in `installer/`.
- Most codes come from the [60FPS-AR-CHEATS-3DS](https://github.com/Reshiban/60FPS-AR-CHEATS-3DS) list and the [GBAtemp 60 FPS thread](https://gbatemp.net/threads/60-fps-patches-cheat-codes-releases-and-discussion.550527/).
