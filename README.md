# 3DS Patcher

60 FPS patches for 3DS games, made for Luma3DS on a New 3DS.

## Install
1. Download the zip from [Releases](https://github.com/MercuryUwU/3DS-Patcher/releases).
2. Copy the `luma` folder to the root of your SD card and merge it.
3. Start the game and press **L + Down + Select** to open Rosalina.
4. Open **Cheats** and turn on one 60 FPS cheat that matches your game version.

For the best result, turn on **New 3DS: Clock + L2**. If you still have an old auto 60 plugin for the same game in `luma/plugins/<title ID>/`, delete that folder first.

## New in 1.1
- **Yo-kai Watch 3:** the old cheat wrote 4 bytes where only 1 is the frame limit. It now changes just that byte. There is also an auto-find cheat to try on v1.3.
- **Yo-kai Watch 1, 2 and both Blasters:** same fix. Yo-kai Watch 1 now has the right v1.2 address.
- **Terry's Wonderland ENG:** now uses the code for the English patched version.
- **Dragon Quest VIII:** no longer writes to memory before the game is ready.
- **Fire Emblem Echoes:** the old `code.ips` was for another version and is replaced by a cheat.
- **Added:** cheats for Majora's Mask, Bowser's Inside Story, Mario 3D Land, Sonic Lost World and NSMB2 Gold.
- **9 new games**, made from game code and not tested on a 3DS yet.
- Most cheats have a version where you hold a button for 30 FPS.

## Games

### Normal speed
| Game | Title ID | Version |
|---|---|---|
| Yo-kai Watch | `0004000000167700` | 1.2, 1.0 |
| Yo-kai Watch 2: Psychic Specters | `00040000001B2700` | |
| Yo-kai Watch 3 | `00040000001D6700` | 1.2, auto-find for 1.3 |
| Yo-kai Watch Blasters: Red Cat Corps | `00040000001CEB00` | 2.4, 2.1, 1.0 |
| Yo-kai Watch Blasters: White Dog Squad | `00040000001CEF00` | 2.4, 2.1 |
| Yo-kai Watch Busters 2: Sword (JPN) | `00040000001C9400` | 1.5, 1.4, 1.2, 1.0 |
| Pokémon Alpha Sapphire | `000400000011C500` | 1.4 |
| Mario & Luigi: Paper Jam (battles stay 30) | `0004000000132700` | |
| Bowser's Inside Story + Bowser Jr.'s Journey | `00040000001D1400` | 1.2 |
| Luigi's Mansion | `00040000001D1900` | |
| Kingdom Hearts 3D | `000400000008D300` | |
| Bravely Second | `000400000017BA00` | |
| Majora's Mask 3D | `0004000000125500` | 1.1, 1.0 |
| Fire Emblem Echoes (45 to 55 FPS) | `00040000001B4000` | |
| Metal Gear Solid: Snake Eater 3D (often too heavy) | `0004000000081E00` | 1.1, 1.0 |
| New Super Mario Bros. 2 Gold (already 60) | `0004000000137E00` | |

### Game runs faster
| Game | Title ID | Version |
|---|---|---|
| Dragon Quest VIII | `000400000018F100` | |
| Dragon Quest Monsters: Terry's Wonderland 3D | `0004000000074600` | ENG, JPN |
| Dragon Quest Monsters 2 (JPN) | `00040000000CF500` | 1.1, 1.0 |
| Fire Emblem Awakening | `00040000000A0500` | |
| Fire Emblem Fates: Special Edition | `0004000000179800` | |
| Final Fantasy Explorers | `000400000016ED00` | |
| Puzzle & Dragons Z + Super Mario Bros. | `0004000000137700` | unknown |
| Super Mario 3D Land | `0004000000054000` | |
| Tales of the Abyss | `0004000000061300` | |
| Sonic Lost World | `00040000000C8C00` | |
| Hyrule Warriors Legends (JPN) | `000400000017D500` | 1.6.0 |

### New and not tested on a 3DS
These check the game code first and do nothing on a different version. Use a spare save.

| Game | Title ID | Speed |
|---|---|---|
| Digimon World Re:Digitize Decode (JPN) | `00040000000AFC00` | should be normal |
| Chibi-Robo! Zip Lash | `0004000000163000` | should be normal |
| Pokémon Mystery Dungeon: Gates to Infinity | `00040000000BA800` | may be faster |
| Pokémon Super Mystery Dungeon | `0004000000174600` | may be faster |
| Medarot 9 Kuwagata (JPN) | `0004000000174F00` | may be faster |
| Dragon Quest Monsters: Joker 3 (JPN) | `000400000016AD00` | may be faster |
| Dragon Quest VII | `000400000018EF00` | may be faster |
| 7th Dragon III Code: VFD | `000400000018F800` | may be faster |
| Captain Toad: Treasure Tracker | `00040000001CB100` | may be faster |

### No 60 FPS patch
Ocarina of Time, Sticker Star, Dream Team, Project X Zone 1 and 2, Sonic Generations, The Sims 3.

## Warnings
- **Back up your save first.** These patches can crash or have bugs.
- **Game crashes?** Turn the cheat off, or delete `luma/titles/<title ID>/cheats.txt`.
- **Cheat does nothing?** Your game version is probably different.
- The `optional-auto` folder has patches that load at game start. Read its README before you use it.
- This repo has patch files only. No ROMs, translation files or game dumps.

## Build
`python3 tools/build.py` checks every patch and writes the zip to `dist/`.

## Credits
Most codes come from the [Reshiban 60 FPS cheat database](https://github.com/Reshiban/60fps-ar-cheats-3ds) by @NanashiFinal13, @Hazerou, @lucky, @Shay, @blizzardy, @Voxel and LazyTomato. Each cheat file names its author. Project Restoration by leoetlino. Sango plugin by David Darras.
