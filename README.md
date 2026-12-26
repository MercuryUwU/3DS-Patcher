# 3DS Patcher

Mercury 3DS 60 FPS patches for USA games on their last update. 60 FPS turns on by itself when the game starts: no cheat menu, no FPS counter. Games that would run too fast at 60 start at their normal speed instead, and you can turn 60 on with buttons.

## Install
Back up your saves first.

**One game.** Click **Download** next to the game in the tables below, unzip it, and copy the `luma/` folder to the root of your SD card. Choose merge and replace. Each game's folder has its own steps.

**All 30 USA games at once.** Use the installer app. It is a small 3DS program that puts every patch on your SD card for you:
1. [Download usa-auto60-installer.3dsx](https://github.com/MercuryUwU/3DS-Patcher/raw/main/usa-auto60-installer.3dsx) on your computer. If it asks, sign in to GitHub first.
2. Turn the 3DS off, put its SD card in the computer and copy the file into the folder named `3ds`. Make that folder if it is not there. You can also leave the card in and send the file to `/3ds/` over Wi-Fi with a 3DS app such as 3dsDL.
3. Put the SD card back, turn the 3DS on, and open the Homebrew Launcher.
4. Open **USA Auto 60 FPS**, press A, and wait for the list of results.
5. Press START. The 3DS restarts.
6. Start a game from the HOME Menu as normal.

The app copies every patch, moves old patches for those games to `/3ds/usa60-backup`, turns the Plugin Loader on, turns on the speed boost if you have a New 3DS, and tells you if a downloaded game is missing the update its patch needs.

**Always.**
- You need Luma3DS 13.0 or newer. Hold Select while turning the 3DS on to see your version.
- Got error `0xd8e07403` ("Outdated plugin loader")? You have the first version of these patches. Download the installer again and press A.
- In Rosalina (L + Down + Select), set **Plugin Loader** to **Enabled**. The installer app does this for you.
- Each folder in `luma/plugins/` must hold only one `.3gx` file. Luma loads the first one it finds.
- Hold Select while turning the 3DS on and turn on **Enable game patching**. Sonic Generations and Project X Zone need it.
- New 3DS only: hold Select while turning the 3DS on and set **New 3DS CPU** to **Clock+L2**. Without it most of these games cannot reach 60. The installer app does this for you. It applies to every game, so if another game acts up, press Y in the app to turn it off.

**Switch between 60 and normal.** Press **L + R + D-pad Down** in the game. Use it if a game is too fast or glitchy, or to turn 60 on in a game marked "Starts at its normal speed". This works in every game except Yo-kai Watch 1, Super Mario 3D Land, Alpha Sapphire, Ocarina of Time, Sonic Generations and Project X Zone.

**Did it work?** The screen flashes for a moment when a plugin loads. Then press Select in the game: a menu named "Auto 60 FPS" opens. Yo-kai Watch 1 and Super Mario 3D Land have no menu. If it opens but the game is still at 30, your game version does not match the patch.

**Game crashes?** Delete that game's folder in `luma/plugins/` or `luma/titles/`. The game goes back to normal and your save stays.

## What to expect
No patch can make the 3DS faster. A heavy game still drops below 60 in busy scenes. The games marked "New" have only been checked on a computer so far.

"Fast" means the game itself also runs faster, up to double speed, because its timing is tied to the frame rate.

| Game | Title ID | What to expect | Download |
|---|---|---|---|
| [Pokemon Alpha Sapphire v1.4](games/Pokemon-Alpha-Sapphire/) | `000400000011C500` | Normal speed | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Pokemon-Alpha-Sapphire/Pokemon-Alpha-Sapphire.zip) |
| [Yo-kai Watch Blasters White v2.4](games/Yo-kai-Watch-Blasters-White/) | `00040000001CEF00` | Normal speed | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Yo-kai-Watch-Blasters-White/Yo-kai-Watch-Blasters-White.zip) |
| [Yo-kai Watch Blasters Red v2.4](games/Yo-kai-Watch-Blasters-Red/) | `00040000001CEB00` | Normal speed | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Yo-kai-Watch-Blasters-Red/Yo-kai-Watch-Blasters-Red.zip) |
| [Yo-kai Watch 1 v1.2](games/Yo-kai-Watch-1/) | `0004000000167700` | Normal speed. The camera follows you. Works well on a New 2DS XL | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Yo-kai-Watch-1/Yo-kai-Watch-1.zip) |
| [Super Mario 3D Land](games/Super-Mario-3D-Land/) | `0004000000054000` | Normal speed. On a New 2DS XL: 60 in small areas, about 30 on big maps | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Super-Mario-3D-Land/Super-Mario-3D-Land.zip) |
| [Yo-kai Watch 2 Psychic Specters](games/Yo-kai-Watch-2-Psychic-Specters/) | `00040000001B2700` | Speed not confirmed | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Yo-kai-Watch-2-Psychic-Specters/Yo-kai-Watch-2-Psychic-Specters.zip) |
| [Yo-kai Watch 3](games/Yo-kai-Watch-3/) | `00040000001D6700` | Code made for v1.2, not checked on v1.3 | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Yo-kai-Watch-3/Yo-kai-Watch-3.zip) |
| [Mario & Luigi Paper Jam](games/Mario-Luigi-Paper-Jam/) | `0004000000132700` | World 60, battles stay 30 | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Mario-Luigi-Paper-Jam/Mario-Luigi-Paper-Jam.zip) |
| [Bowser's Inside Story v1.2](games/Bowsers-Inside-Story/) | `00040000001D1400` | Normal speed, starts after about 10 seconds. Can block a path in Dimble Woods | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Bowsers-Inside-Story/Bowsers-Inside-Story.zip) |
| [Kingdom Hearts 3D](games/Kingdom-Hearts-3D/) | `000400000008D300` | Normal speed. Hold R for 30 | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Kingdom-Hearts-3D/Kingdom-Hearts-3D.zip) |
| [Luigi's Mansion](games/Luigis-Mansion/) | `00040000001D1900` | Normal speed, cutscenes stay at 30. Hold B for 30 | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Luigis-Mansion/Luigis-Mansion.zip) |
| [Bravely Second](games/Bravely-Second/) | `000400000017BA00` | Speed not confirmed, crashes reported | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Bravely-Second/Bravely-Second.zip) |
| [Puzzle & Dragons Z + Mario](games/Puzzle-Dragons-Z-Mario/) | `0004000000137700` | Normal speed: 60 in dungeons, 30 in the overworld. New patch, not tried on a 3DS yet | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Puzzle-Dragons-Z-Mario/Puzzle-Dragons-Z-Mario.zip) |
| [Fire Emblem Echoes v1.1](games/Fire-Emblem-Echoes/) | `00040000001B4000` | Normal speed, about 45 in dungeons and 50 to 55 in battle. New patch, not tried on a 3DS yet | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Fire-Emblem-Echoes/Fire-Emblem-Echoes.zip) |
| [Fire Emblem Awakening](games/Fire-Emblem-Awakening/) | `00040000000A0500` | Should be normal speed, 55 to 60 with drops to 42. Hold R for 30 | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Fire-Emblem-Awakening/Fire-Emblem-Awakening.zip) |
| [Fire Emblem Fates Special Edition](games/Fire-Emblem-Fates-Special-Edition/) | `0004000000179800` | Should be normal speed, 55 to 60. Hold R for 30 | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Fire-Emblem-Fates-Special-Edition/Fire-Emblem-Fates-Special-Edition.zip) |
| [Metal Gear Solid 3D v1.1](games/Metal-Gear-Solid-3D/) | `0004000000081E00` | Too heavy for 60: slows down | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Metal-Gear-Solid-3D/Metal-Gear-Solid-3D.zip) |
| [Majora's Mask 3D v1.1](games/Majoras-Mask-3D/) | `0004000000125500` | Starts at its normal speed. At 60: double speed, often drops to 30 | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Majoras-Mask-3D/Majoras-Mask-3D.zip) |
| [Dragon Quest VIII v1.0](games/Dragon-Quest-VIII/) | `000400000018F100` | Starts at its normal speed. At 60: fast, about 45 to 50 | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Dragon-Quest-VIII/Dragon-Quest-VIII.zip) |
| [Final Fantasy Explorers](games/Final-Fantasy-Explorers/) | `000400000016ED00` | Starts at its normal speed. At 60: fast, does not always work | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Final-Fantasy-Explorers/Final-Fantasy-Explorers.zip) |
| [Sonic Lost World](games/Sonic-Lost-World/) | `00040000000C8C00` | Starts at its normal speed. At 60: double speed | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Sonic-Lost-World/Sonic-Lost-World.zip) |
| [Pokemon Mystery Dungeon Gates](games/Pokemon-Mystery-Dungeon-Gates/) | `00040000000BA800` | Starts at its normal speed. At 60: probably fast. New patch, not tried on a 3DS yet | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Pokemon-Mystery-Dungeon-Gates/Pokemon-Mystery-Dungeon-Gates.zip) |
| [Sonic Generations](games/Sonic-Generations/) | `0004000000062300` | Should be normal speed (`code.ips`) | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Sonic-Generations/Sonic-Generations.zip) |
| [Project X Zone](games/Project-X-Zone/) | `00040000000C6400` | Should be normal speed (`code.ips`) | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Project-X-Zone/Project-X-Zone.zip) |
| [7th Dragon III Code VFD](games/7th-Dragon-III-Code-VFD/) | `000400000018F800` | Should be normal speed. New, not tried on a 3DS yet | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/7th-Dragon-III-Code-VFD/7th-Dragon-III-Code-VFD.zip) |
| [Chibi-Robo! Zip Lash](games/Chibi-Robo-Zip-Lash/) | `0004000000163000` | Should be normal speed. New, not tried on a 3DS yet | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Chibi-Robo-Zip-Lash/Chibi-Robo-Zip-Lash.zip) |
| [Captain Toad: Treasure Tracker](games/Captain-Toad-Treasure-Tracker/) | `00040000001CB100` | Starts at its normal speed. At 60: probably double speed. New, not tried on a 3DS yet | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Captain-Toad-Treasure-Tracker/Captain-Toad-Treasure-Tracker.zip) |
| [Dragon Quest VII](games/Dragon-Quest-VII/) | `000400000018EF00` | Starts at its normal speed. At 60: probably double speed. New, not tried on a 3DS yet | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Dragon-Quest-VII/Dragon-Quest-VII.zip) |
| [Paper Mario: Sticker Star](games/Paper-Mario-Sticker-Star/) | `00040000000A5E00` | Starts at its normal speed. At 60: double speed, with a little static now and then | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Paper-Mario-Sticker-Star/Paper-Mario-Sticker-Star.zip) |
| [Pokemon Super Mystery Dungeon](games/Pokemon-Super-Mystery-Dungeon/) | `0004000000174600` | Starts at its normal speed. At 60: probably double speed. New, not tried on a 3DS yet. Made for the game without its update; with the update it may change nothing | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Pokemon-Super-Mystery-Dungeon/Pokemon-Super-Mystery-Dungeon.zip) |

## Optional games
The installer app leaves these out.
- Ocarina of Time is risky.
- Hyrule Warriors Legends was sold in the USA too, but this patch is only for a Japanese copy.
- The two Dragon Quest Monsters games and Yo-kai Watch Busters 2 were only sold in Japan.

| Game | Title ID | What to expect | Download |
|---|---|---|---|
| [Ocarina of Time 3D](games/Ocarina-of-Time-3D/) | `0004000000033500` | Risky. The code's region is not known. It can freeze the game or damage a save. Starts after about 10 seconds | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Ocarina-of-Time-3D/Ocarina-of-Time-3D.zip) |
| [Dragon Quest Monsters Terry's Wonderland (English, v1.1)](games/Dragon-Quest-Monsters-Terrys-Wonderland/) | `0004000000074600` | Starts at its normal speed. At 60: fast | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Dragon-Quest-Monsters-Terrys-Wonderland/Dragon-Quest-Monsters-Terrys-Wonderland.zip) |
| [Dragon Quest Monsters 2 (English, v1.0)](games/Dragon-Quest-Monsters-2/) | `00040000000CF500` | Starts at its normal speed. At 60: fast | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Dragon-Quest-Monsters-2/Dragon-Quest-Monsters-2.zip) |
| [Hyrule Warriors Legends v1.6 (Japanese copy)](games/Hyrule-Warriors-Legends/) | `000400000017D500` | Starts at its normal speed. At 60: double speed, unstable | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Hyrule-Warriors-Legends/Hyrule-Warriors-Legends.zip) |
| [Yo-kai Watch Busters 2 Sword v1.5](games/Yo-kai-Watch-Busters-2-Sword/) | `00040000001C9400` | Replaces the English mod loader, so the game goes back to Japanese. To keep English, use the cheat file in `patches/00040000001C9400/` instead | [Download](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Yo-kai-Watch-Busters-2-Sword/Yo-kai-Watch-Busters-2-Sword.zip) |

## Notes
- This repo has patch files only. No ROMs, translation files or game dumps.
