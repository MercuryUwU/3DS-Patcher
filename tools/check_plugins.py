#!/usr/bin/env python3
"""Check that Luma3DS will accept every plugin.3gx in this repository.

Luma refuses a plugin whose target list does not contain the running game, or
whose code does not match the checksum in its header. Released versions, 13.0 to
13.5, also refuse format version 3 (error 0xd8e07403). Version 2 works in all. Run from anywhere:

    python3 tools/check_plugins.py
"""
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def check(path):
    data = path.read_bytes()
    if data[:8] != b"3GX$0002":
        return "", ["not a 3GX version 2 file"]

    title_id = int(path.parent.name, 16) & 0xFFFFFFFF
    title_len, title_off = struct.unpack_from("<2I", data, 0x18)
    name = data[title_off:title_off + title_len].rstrip(b"\0").decode()
    checksum, = struct.unpack_from("<I", data, 0x34)
    code_off, = struct.unpack_from("<I", data, 0x58)
    size = sum(struct.unpack_from("<3I", data, 0x64))
    count, targets_off = struct.unpack_from("<2I", data, 0x80)
    targets = struct.unpack_from(f"<{count}I", data, targets_off)

    errors = []
    if count and title_id not in targets:
        errors.append("made for another game: " + ", ".join(f"{t:08X}" for t in targets))
    if sum(struct.unpack_from(f"<{size // 4}I", data, code_off)) & 0xFFFFFFFF != checksum:
        errors.append("checksum does not match the code")
    return name, errors


def main():
    plugins = sorted(ROOT.glob("games/*/luma/plugins/*/plugin.3gx"))
    failed = 0
    for path in plugins:
        name, errors = check(path)
        failed += bool(errors)
        print(f"{'BAD' if errors else 'ok '} {path.parent.name} {name}")
        for error in errors:
            print(f"      {error}")
    print(f"{len(plugins) - failed} of {len(plugins)} plugins are fine")
    return 1 if failed or not plugins else 0


if __name__ == "__main__":
    sys.exit(main())
