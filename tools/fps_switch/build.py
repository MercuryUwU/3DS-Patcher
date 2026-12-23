#!/usr/bin/env python3
"""Add the 60/normal frame rate switch (switch.c) to the plugins, and make the
plugins for games without a published 60 FPS code (codepatch.c).

    DEVKITARM=/opt/devkitpro/devkitARM python3 tools/fps_switch/build.py

Can be run again on plugins that already have the switch. Run
tools/check_plugins.py and tools/make_zips.py afterwards.
"""
import os
import struct
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
GCC = Path(os.environ.get("DEVKITARM", "/opt/devkitpro/devkitARM")) / "bin/arm-none-eabi-gcc"
OBJCOPY = GCC.with_name("arm-none-eabi-objcopy")
BASE = 0x07000100
NS = "_ZN18CTRPluginFramework"

# Title ID: writes that give the normal frame rate, as (address, size, value)
# with an optional (check address, check value). The values are the default ones
# in https://github.com/Reshiban/60FPS-AR-CHEATS-3DS. Metal Gear Solid 3D uses
# 30 instead of its default 20.
#
# Left out because the normal value is not known or the patch changes code:
# Ocarina of Time, Alpha Sapphire. Puzzle & Dragons Z has its own code, puzzle.c.
NORMAL = {
    "000400000017BA00": [(0x080002B8, 4, 0x1E)],
    "00040000000CF500": [(0x080D82CC, 4, 2)],
    "0004000000074600": [(0x08063CC4, 1, 2)],
    "000400000018F100": [(0x082A6FDA, 2, 1), (0x082A6FDC, 2, 0x1E)],
    "000400000016ED00": [(0x080927E8, 1, 2)],
    "00040000000A0500": [(0x004BDEFC, 1, 2)],
    "0004000000179800": [(0x006DCA94, 1, 2)],
    "000400000017D500": [(0x080662E8, 4, 1)],
    "000400000008D300": [(0x0055BDE0, 1, 2)],
    "00040000001D1900": [(0x004BECC0, 1, 2)],
    "0004000000125500": [(0x006A4A14, 1, 2)],
    "0004000000081E00": [(0x00947FC0, 2, 0x0101)],
    "00040000000C8C00": [(0x080003A0, 1, 1)],
    "0004000000061300": [(0x0050B71C, 1, 2)],
    "0004000000167700": [(0x00601951, 1, 2)],
    "00040000001B2700": [(0x0086126D, 1, 2)],
    "00040000001D6700": [(0x0092B615, 1, 2)],
    "00040000001CEB00": [(0x006BD965, 1, 2)],
    "00040000001CEF00": [(0x006BD965, 1, 2)],
    "00040000001C9400": [(0x008F5615, 1, 2)],
    "00040000001D1400": [(a + 1, 1, 1, a, 0x01000001) for a in (0x30000074, 0x320DA3AC, 0x30000064, 0x30000044)],
    "0004000000132700": [(a + 1, 1, 1, a, 0x01010001) for a in (0x36949F7C, 0x36949178, 0x32D49F7C, 0x32D49178, 0x30A98AFC)],
}

# Writes that the published 60 FPS code has and Apply60 lacks: the 30 FPS lock in
# Dragon Quest VIII.
FAST = {
    "000400000018F100": [(0x082A6FDA, 2, 0)],
}

# Games whose movement is tied to the frame rate, so 60 FPS is about double speed.
# They start at their normal frame rate, and the buttons turn 60 on.
START_NORMAL = {
    "0004000000125500",  # Majora's Mask 3D
    "0004000000061300",  # Tales of the Abyss
    "00040000000A0500",  # Fire Emblem Awakening
    "0004000000179800",  # Fire Emblem Fates
    "00040000000C8C00",  # Sonic Lost World
    "000400000016ED00",  # Final Fantasy Explorers
    "000400000018F100",  # Dragon Quest VIII
    "00040000000BA800",  # Pokemon Mystery Dungeon Gates
    "0004000000174600",  # Pokemon Super Mystery Dungeon
    "00040000001CB100",  # Captain Toad
    "000400000018EF00",  # Dragon Quest VII
    "00040000000A5E00",  # Paper Mario Sticker Star
    "0004000000074600",  # Dragon Quest Monsters Terry's Wonderland
    "00040000000CF500",  # Dragon Quest Monsters 2
    "000400000017D500",  # Hyrule Warriors Legends
}

# Puzzle & Dragons Z + Mario: only its overworld runs too fast at 60.
PUZZLE = "0004000000137700"

# Luigi's Mansion: its cutscenes run too fast at 60. This word is 0 in them.
CUTSCENE = {"00040000001D1900": 0x0049416C}

# Games without a published code, or whose code did not do enough: their plugins are made from the Alpha Sapphire
# one, which can also change instructions. Each entry is
#   ((address, number of instructions, sum, hash, can move), {instruction: new value})
# with sum and hash as in codepatch.c. The addresses are those of the first
# release; codepatch.c looks elsewhere if an update moved the code.
TEMPLATE = ROOT / "games/Pokemon-Alpha-Sapphire/luma/plugins/000400000011C500/plugin.3gx"
NEW = {
    # Frame interval 2 -> 1, smallest time step 2 -> 1 and a main loop that
    # passes on the measured number of screen refreshes (1 to 3, was 2 or 3).
    "000400000018F800": [
        ((0x122F58, 8, 0xC1320425, 0x06827A8E, 1), {4: 0xE3A03001}),
        ((0x123018, 12, 0xB00E4E31, 0x83162BE8, 1), {4: 0xE35005FE}),
        ((0x123128, 7, 0xAAE2B9AC, 0xEF4CF19B, 1), {3: 0x3F800000}),
        ((0x10F518, 26, 0x60DED014, 0xF51D5A31, 0), {3: 0xE3500003, 4: 0xC3A00003, 5: 0xE3500001, 6: 0xB3A00001, 7: 0xE1A09000, 8: 0xEA000004, 9: 0xE320F000, 10: 0xE320F000, 11: 0xE320F000, 12: 0xEA000007, 13: 0xE320F000, 14: 0xE5940000, 15: 0xEB002144, 16: 0xEB03D538, 17: 0xE1A01000, 18: 0xE5940000, 19: 0xE1A02009, 21: 0xE1A00009}),
    ],
    # Frame interval 2 -> 1. The game measures the time between frames.
    "0004000000163000": [
        ((0x1172D8, 8, 0x4C8DFD06, 0xA8EBA077, 1), {3: 0xE3A00001}),
        ((0x10A5C0, 10, 0x207C4794, 0x0462AD4D, 1), {4: 0xEEF00A48, 5: 0xE320F000}),
    ],
    # No wait for a second screen refresh. The game has a fixed time step.
    "00040000001CB100": [
        ((0x3766A0, 10, 0x4844B424, 0x8FEE39D5, 1), {2: 0xEA00000A}),
        ((0x376964, 10, 0x7CD54046, 0x851388A9, 1), {3: 0xEA00000B}),
    ],
    "000400000018EF00": [
        ((0x23A8FC, 12, 0xE85E75F5, 0x30D6985A, 1), {6: 0xE320F000}),
        ((0x23AA3C, 10, 0x215B0DDF, 0x1B89ACDA, 1), {3: 0xE320F000}),
    ],
    "00040000000A5E00": [
        ((0x325C74, 8, 0x554FA462, 0x38F78807, 1), {3: 0xE3A00001}),
        ((0x325D0C, 10, 0xEFC950B7, 0x72802C18, 1), {3: 0xE3A00001}),
    ],
    # Smallest frame interval 2 -> 1, for the wait and for the measured time step.
    # The published code fixes the time step instead, so the game slows down
    # whenever it cannot hold 60.
    "00040000001B4000": [
        ((0x1060F0, 12, 0x4745B00A, 0xA3BD4897, 1), {7: 0x03A04001}),
        ((0x1097A4, 12, 0x00559210, 0x0D1761D9, 1), {3: 0xE3A02001, 4: 0x05903014}),
    ],
    # These two games also wait 17 ms before showing a frame, longer than one
    # screen refresh. The published code for Gates leaves that wait in.
    "00040000000BA800": [
        ((0x4A695C, 8, 0x25863DC4, 0xB3D19CF1, 1), {5: 0xE320F000}),
        ((0x4A69E0, 8, 0xE394B98A, 0xAA2B0745, 1), {6: 0xE3A07001}),
    ],
    "0004000000174600": [
        ((0x66448C, 8, 0x1B7D38F3, 0x4D06184E, 1), {5: 0xE320F000}),
        ((0x6644D8, 8, 0xBF32D007, 0xF545F8AE, 1), {5: 0xE3A07001}),
    ],
}
NAMES = {
    "00040000001B4000": ("Fire-Emblem-Echoes", "Fire Emblem Echoes"),
    "00040000000BA800": ("Pokemon-Mystery-Dungeon-Gates", "Mystery Dungeon Gates"),
    "000400000018F800": ("7th-Dragon-III-Code-VFD", "7th Dragon III Code VFD"),
    "0004000000163000": ("Chibi-Robo-Zip-Lash", "Chibi-Robo Zip Lash"),
    "00040000001CB100": ("Captain-Toad-Treasure-Tracker", "Captain Toad"),
    "000400000018EF00": ("Dragon-Quest-VII", "Dragon Quest VII"),
    "00040000000A5E00": ("Paper-Mario-Sticker-Star", "Sticker Star"),
    "0004000000174600": ("Pokemon-Super-Mystery-Dungeon", "Super Mystery Dungeon"),
}

# The first two instructions of every Apply60: push {fp, lr}; add fp, sp, #4
PROLOGUE = bytes.fromhex("00482de904b08de2")
JUMP = 0xE51FF004  # ldr pc, [pc, #-4]


def read_symbols(data):
    count, table, names = struct.unpack_from("<3I", data, 0x88)
    symbols = {}
    for i in range(count):
        address, _, _, name = struct.unpack_from("<IHHI", data, table + 12 * i)
        start = names + name
        symbols[data[start:data.index(b"\0", start)].decode("latin1")] = address
    return symbols


def compile_code(settings, start, functions):
    """Return the machine code of the C text in settings, linked to run at start."""
    script = f"""SECTIONS {{ . = {start:#x}; .all : {{ *(.text.first) *(.text*) *(.rodata*) *(.data*) *(.bss*) *(COMMON) . = ALIGN(4); }}
/DISCARD/ : {{ *(.ARM*) *(.comment) *(.note*) }} }}"""
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "s.c").write_text(settings)
        (tmp / "s.ld").write_text(script)
        subprocess.run([GCC, "-Os", "-marm", "-march=armv6k", "-mfloat-abi=hard", "-ffreestanding", "-fno-builtin",
                        "-fno-toplevel-reorder", "-Wall", "-nostdlib", "-Wl,--build-id=none,--no-warn-rwx-segments", "-T", tmp / "s.ld",
                        *(f"-Wl,--defsym={name}={address:#x}" for name, address in functions.items()),
                        "-e", "run", tmp / "s.c", "-o", tmp / "s.elf"], check=True)
        subprocess.run([OBJCOPY, "-O", "binary", "--set-section-flags", ".all=alloc,load,contents", tmp / "s.elf", tmp / "s.bin"], check=True)
        return (tmp / "s.bin").read_bytes()


def compile_switch(title, start, apply60, symbols):
    def table(name, writes):
        rows = "".join("{%s}," % ",".join(hex(v) for v in (w + (0, 0))[:5]) for w in writes or [(0, 0, 0)])
        return f"const Write {name}Writes[] = {{{rows}}};\nconst u32 {name}WriteCount = {len(writes)};"

    return compile_code(f"""
#include "{HERE / 'switch.c'}"
{table("normal", NORMAL[title])}
{table("fast", FAST.get(title, []))}
const u32 cutsceneAddress = {CUTSCENE.get(title, 0):#x};
const u32 startNormal = {int(title in START_NORMAL)};
// Runs the two instructions that the jump replaced, then the rest of Apply60.
__attribute__((naked)) void Apply60(void)
{{
	__asm__("push {{fp, lr}}\\n add fp, sp, #4\\n ldr pc, =%c0" :: "i"({apply60 + 8:#x}));
}}
""", start, {
        "IsKeysPressed": symbols[NS + "10Controller13IsKeysPressedEm"],
        "IsValidAddress": symbols[NS + "11ProcessImpl14IsValidAddressEm"],
    })


def compile_puzzle(title, start, apply60, symbols):
    return compile_code(f'#include "{HERE / "puzzle.c"}"\n', start, {
        "IsKeysPressed": symbols[NS + "10Controller13IsKeysPressedEm"],
        "IsValidAddress": symbols[NS + "11ProcessImpl14IsValidAddressEm"],
        "PatchGame": symbols[NS + "7Process5PatchEmmPv"],
    })


def compile_codepatch(title, start, apply60, symbols):
    places = "".join("{%s}," % ",".join(hex(v) for v in place) for place, _ in NEW[title])
    edits = [(i, word, value) for i, (_, new) in enumerate(NEW[title]) for word, value in new.items()]
    rows = "".join("{%s}," % ",".join(hex(v) for v in edit) for edit in edits)
    return compile_code(f"""
#include "{HERE / 'codepatch.c'}"
const Place places[] = {{{places}}};
const u32 placeCount = {len(NEW[title])};
const Edit edits[] = {{{rows}}};
const u32 editCount = {len(edits)};
const u32 startNormal = {int(title in START_NORMAL)};
u32 found[{len(NEW[title])}];
u32 normal[{len(edits)}];
""", start, {
        "IsKeysPressed": symbols[NS + "10Controller13IsKeysPressedEm"],
        "IsValidAddress": symbols[NS + "11ProcessImpl14IsValidAddressEm"],
        "PatchGame": symbols[NS + "7Process5PatchEmmPv"],
    })


def remove_code(data):
    """Undo add_code, except that the zeroed memory stays part of the file."""
    code_off, _, _, code, ro, rw, bss = struct.unpack_from("<7I", data, 0x58)
    at = read_symbols(data)[NS + "L7Apply60Ev"] - BASE + code_off
    jump, start = struct.unpack_from("<2I", data, at)
    if jump != JUMP:
        return data
    assert bss == 0
    begin, end = start - BASE + code_off, code_off + code + ro + rw
    out = bytearray(data[:begin] + data[end:])
    out[at:at + 8] = PROLOGUE
    struct.pack_into("<I", out, 0x6C, rw - (end - begin))
    table, names = struct.unpack_from("<2I", data, 0x8C)
    struct.pack_into("<2I", out, 0x8C, table - (end - begin), names - (end - begin))
    return bytes(out)


def add_code(title, data, compile_it):
    """Make the plugin run the compiled code instead of Apply60."""
    code_off, ro_off, data_off, code, ro, rw, bss = struct.unpack_from("<7I", data, 0x58)
    assert (ro_off, data_off) == (code_off + code, code_off + code + ro)
    symbols = read_symbols(data)
    apply60 = symbols[NS + "L7Apply60Ev"]
    at = apply60 - BASE + code_off
    assert data[at:at + 8] == PROLOGUE

    # The new code goes after the zeroed memory, so that memory becomes part of the file.
    start = BASE + code + ro + rw + bss
    added = compile_it(title, start, apply60, symbols)
    segment_end = code_off + code + ro + rw
    out = bytearray(data[:segment_end] + bytes(bss) + added + data[segment_end:])
    struct.pack_into("<2I", out, at, JUMP, start)
    struct.pack_into("<2I", out, 0x6C, rw + bss + len(added), 0)

    grown = bss + len(added)
    table, names = struct.unpack_from("<2I", data, 0x8C)
    assert table >= segment_end and names >= segment_end
    struct.pack_into("<2I", out, 0x8C, table + grown, names + grown)
    size = code + ro + rw + grown
    struct.pack_into("<I", out, 0x34, sum(struct.unpack_from(f"<{size // 4}I", out, code_off)) & 0xFFFFFFFF)
    return bytes(out)


def new_plugin(title):
    """Return the plugin of a game in NEW."""
    data = bytearray(TEMPLATE.read_bytes())
    # The lengths and places of the author, title, summary and description.
    for field, text in ((0x18, f"Auto 60 FPS - {NAMES[title][1]}"), (0x28, "Applies the 60 FPS patch automatically.")):
        size, at = struct.unpack_from("<2I", data, field)
        assert len(text) < size
        data[at:at + size] = text.encode().ljust(size, b"\0")
    count, at = struct.unpack_from("<2I", data, 0x80)
    assert count == 1
    struct.pack_into("<I", data, at, int(title, 16) & 0xFFFFFFFF)
    return add_code(title, bytes(data), compile_codepatch)


def main():
    for title in NEW:
        path = ROOT / "games" / NAMES[title][0] / "luma/plugins" / title / "plugin.3gx"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(new_plugin(title))
        print(f"made       {title}")
    for path in sorted(ROOT.glob("games/*/luma/plugins/*/plugin.3gx")):
        title = path.parent.name
        if title in NEW:
            continue
        if title != PUZZLE and title not in NORMAL:
            print(f"no switch  {title}")
            continue
        path.write_bytes(add_code(title, remove_code(path.read_bytes()), compile_puzzle if title == PUZZLE else compile_switch))
        print(f"added      {title}")


if __name__ == "__main__":
    main()
