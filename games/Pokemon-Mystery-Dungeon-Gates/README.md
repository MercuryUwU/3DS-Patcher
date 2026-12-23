# Pokemon Mystery Dungeon Gates

Title ID: `00040000000BA800`

**What to expect:** May do nothing: the code was only seen working on an emulator.

**Too fast or glitchy?** Press **L + R + D-pad Down** in the game to go back to its normal frame rate. Press it again for 60.

## Install
1. Back up your save.
2. [Download Pokemon-Mystery-Dungeon-Gates.zip](https://github.com/MercuryUwU/3DS-Patcher/raw/main/games/Pokemon-Mystery-Dungeon-Gates/Pokemon-Mystery-Dungeon-Gates.zip) and unzip it.
3. Copy the `luma/` folder to the root of your SD card. Choose merge and replace.
4. Make sure `luma/plugins/00040000000BA800/` on the SD card holds only `plugin.3gx`.
5. Delete `luma/titles/00040000000BA800/code.ips` if you have it. The old patch and this one must not run together.
6. In Rosalina (L + Down + Select), set **Plugin Loader** to **Enabled**.
7. New 3DS only: hold Select while turning the 3DS on and set **New 3DS CPU** to **Clock+L2**.

If the game crashes, delete `luma/plugins/00040000000BA800/plugin.3gx` from the SD card. Your save stays.
