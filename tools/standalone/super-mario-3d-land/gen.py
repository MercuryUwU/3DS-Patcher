#!/usr/bin/env python3
"""Turn original.ips into patch.h for the plugin.

The patch keeps its own data right after the game's memory, where nothing is
allocated without a changed game header. The plugin has that data in its own
memory instead, so every pointer to it is listed as "moved".

The patch also has instructions that the 3DS processor does not know (vmov.f32
with a constant needs VFPv3, the 3DS has VFPv2). An emulator may run them, a 3DS
stops there. In the big block of new code they become loads of a constant after
it. Another block has no free space after it, so its one becomes a call to a
tiny function that loads the constant, also after the big block.
"""
import struct, sys

CODE, DATA, DATA_END = 0x100000, 0x432000, 0x473000
NEXT_PICTURE = 0xFC  # free place in the data for the address of the plugin's function


def records(ips):
    at = 5
    while ips[at:at + 3] != b"EOF":
        offset, size = int.from_bytes(ips[at:at + 3], "big"), int.from_bytes(ips[at + 3:at + 5], "big")
        at += 5
        if size:
            yield offset + CODE, ips[at:at + size]
            at += size
        else:
            yield offset + CODE, ips[at + 2:at + 3] * int.from_bytes(ips[at:at + 2], "big")
            at += 3


def fnv(data):
    h = 0x811C9DC5
    for word, in struct.iter_unpack("<I", data):
        h = (h ^ word) * 0x01000193 & 0xFFFFFFFF
    return h


def constant(word):
    """The value that vmov.f32 sN, #constant loads, or None for any other instruction."""
    if word & 0x0FB00EF0 != 0x0EB00A00:
        return None
    top, low = word >> 16 & 15, word & 15
    exponent = (0x80 if not top & 4 else 0x7C) | top & 3
    return (top >> 3) << 31 | exponent << 23 | low << 19


def branch(at, to, link):
    return (0xEB000000 if link else 0xEA000000) | (to - at - 8 >> 2) & 0xFFFFFF


def for_3ds(edits):
    """Take the VFPv3 instructions out of [address, words] pairs."""
    big = max(edits, key=lambda e: len(e[1]))
    code_end = len(big[1])
    end = lambda: big[0] + 4 * len(big[1])
    for edit in edits:
        address, code = edit
        for i, word in enumerate(code[:code_end]):
            value = constant(word)
            if value is None:
                continue
            at = address + 4 * i
            if edit is big:
                if value not in code[code_end:]:
                    code.append(value)
                distance = code.index(value, code_end) - i - 2
                assert 0 <= distance < 256
                code[i] = word & 0xF0000000 | 0x0D9F0A00 | word & 0x0040F000 | distance
            else:  # the function there has already saved lr
                code[i] = word & 0xF0000000 | branch(at, end(), True) & 0x0FFFFFFF
                big[1] += [0xED9F0A00 | word & 0x0040F000, 0xE12FFF1E, value]  # vldr sN, [pc]; bx lr
            print(f"changed 0x{at:X}: {word:08X} -> {code[i]:08X}, value 0x{value:08X}")


def check_model(edits):
    """The patch follows a pointer in a model that the game may have thrown away.

    An emulator reads 0 from address 0, a 3DS stops. Leave the model alone if
    the pointer cannot be right.
    """
    big = max(edits, key=lambda e: len(e[1]))
    at, skip, more = 0x3A1F50, 0x3A1F74, big[0] + 4 * len(big[1])
    assert big[1][(at - big[0]) // 4] == 0xE5901008  # ldr r1, [r0, #8]
    big[1][(at - big[0]) // 4] = branch(at, more, False)
    big[1] += [
        0xE5901008,                                          # ldr r1, [r0, #8]
        0xE3510302,                                          # cmp r1, #0x08000000, where the 3DS's heap starts
        0x30000000 | branch(more + 8, skip, False) & 0x0FFFFFFF,   # blo skip
        0xE3110003,                                          # tst r1, #3
        0x10000000 | branch(more + 16, skip, False) & 0x0FFFFFFF,  # bne skip
        branch(more + 20, at + 4, False),                    # b back
    ]


def ask_plugin(edits):
    """Let the plugin say how far the picture counter goes on (nextPicture in apply.c)."""
    big = max(edits, key=lambda e: len(e[1]))
    at = (0x3A1784 - big[0]) // 4
    assert big[1][at:at + 2] == [0xE59C1008, 0xE2811001]  # ldr r1, [r12, #8]; add r1, r1, #1
    big[1][at:at + 2] = [0xE1A0E00F, 0xE59CF000 | NEXT_PICTURE]  # mov lr, pc; ldr pc, [r12, #NEXT_PICTURE]


def main(ips_path, game_path, out_path):
    game = open(game_path, "rb").read()
    words, edits, new_code, data = [], [], [], b""
    for address, new in records(open(ips_path, "rb").read()):
        if address == DATA:
            data = new
            continue
        assert len(new) % 4 == 0 and address % 4 == 0 and address < DATA
        new_code.append([address, list(struct.unpack(f"<{len(new) // 4}I", new))])
    for_3ds(new_code)
    check_model(new_code)
    ask_plugin(new_code)
    assert not any(data[NEXT_PICTURE:NEXT_PICTURE + 4])
    for address, new in new_code:
        old = game[address - CODE:address - CODE + 4 * len(new)]
        edits.append((address, len(new), fnv(old), len(words)))
        words += new
    moved = [i for i, w in enumerate(words) if DATA <= w < DATA_END]
    hexes = lambda values: ", ".join(f"0x{v:08X}" for v in values)
    with open(out_path, "w") as out:
        out.write("// Made by gen.py from original.ips\n")
        out.write(f"#define DATA_ADDRESS 0x{DATA:X}u\n#define DATA_SIZE 0x{DATA_END - DATA:X}u\n")
        out.write(f"#define NEXT_PICTURE 0x{NEXT_PICTURE:X}u\n")
        out.write("// address, number of words, hash of the game's own words there, first word in words[]\n")
        out.write("static const Edit edits[] = {\n" + "".join(f"\t{{ 0x{a:X}, {n}, 0x{h:08X}, {f} }},\n" for a, n, h, f in edits) + "};\n")
        out.write(f"static const u32 words[] = {{ {hexes(words)} }};\n")
        out.write(f"static const u16 moved[] = {{ {', '.join(map(str, moved))} }}; // words[] that point to the data\n")
        out.write(f"static const u32 firstData[] = {{ {hexes(struct.unpack(f'<{len(data) // 4}I', data))} }};\n")
    print(len(edits), "places,", len(words), "words,", len(moved), "pointers to the data")


main(*sys.argv[1:])
