#!/usr/bin/env python3
"""Check the patches and build the release zip.

  python3 tools/build.py                 check, then write dist/3DS-Patcher.zip
  python3 tools/build.py --dumps DIR     also check tools/code_patches.json
                                         against <title id>.dec.code dumps

The dumps are only read. Never add them to this repo.
"""
import argparse
import json
import re
import struct
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATCHES = ROOT / "patches"
CODE = re.compile(r"^[0-9A-F]{8} [0-9A-F]{8}$")
MAX_NAME = 38  # Luma cuts longer names, brackets included
LOAD_ADDRESS = 0x100000

# Files that load by themselves at game start. They go in optional-auto/
# because code.ips has no version check.
OPTIONAL = {
    "0004000000054000/code.ips": "luma/titles/0004000000054000/code.ips",
    "00040000000A0500/code.ips": "luma/titles/00040000000A0500/code.ips",
    "0004000000179800/code.ips": "luma/titles/0004000000179800/code.ips",
    "000400000011C500/sango_plugin.3gx": "luma/plugins/000400000011C500/sango_plugin.3gx",
}


def check_cheats(path):
    errors, names, codes = [], [], 0
    for number, raw in enumerate(path.read_text().splitlines(), 1):
        line = raw.strip()
        where = f"{path.relative_to(ROOT)}:{number}"
        if not line or line.startswith("#"):
            continue
        if CODE.match(line):
            if not names:
                errors.append(f"{where}: code before the first cheat name")
            codes += 1
        elif line.startswith("[") and line.endswith("]"):
            if names and not codes:
                errors.append(f"{where}: {names[-1]} has no codes")
            if len(line) > MAX_NAME:
                errors.append(f"{where}: name is longer than {MAX_NAME}")
            if line in names:
                errors.append(f"{where}: name used twice")
            names.append(line)
            codes = 0
        else:
            errors.append(f"{where}: Luma would read this as a cheat name")
    if not codes:
        errors.append(f"{path.relative_to(ROOT)}: last cheat has no codes")
    return errors


def check_code_patches(dumps):
    errors = []
    for game in json.loads((ROOT / "tools/code_patches.json").read_text()):
        title = game["title_id"]
        text = (PATCHES / title / "cheats.txt").read_text()
        data = None
        if dumps:
            dump = dumps / f"{title}.dec.code"
            if dump.exists():
                data = dump.read_bytes()
            else:
                print(f"no dump for {title}, skipped")
        for patch in game["patches"]:
            address = int(patch["address"], 16)
            for prefix, word in (("5", patch["old"]), ("0", patch["new"])):
                if f"{prefix}{address:07X} {word}" not in text:
                    errors.append(f"{title}: cheats.txt does not match {patch}")
            if data is not None:
                found = struct.unpack_from("<I", data, address - LOAD_ADDRESS)[0]
                if found != int(patch["old"], 16):
                    errors.append(f"{title}: {address:08X} is {found:08X} in the dump")
    return errors


def build(out):
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(ROOT / "README.md", "README.md")
        for path in sorted(PATCHES.glob("*/cheats.txt")):
            zf.write(path, f"luma/titles/{path.parent.name}/cheats.txt")
        zf.write(ROOT / "tools/optional-auto.txt", "optional-auto/README.txt")
        for source, target in OPTIONAL.items():
            zf.write(PATCHES / source, f"optional-auto/{target}")
        restoration = PATCHES / "0004000000125500"
        for path in sorted(restoration.rglob("*")):
            if path.is_file() and path.name != "cheats.txt":
                name = path.relative_to(restoration)
                zf.write(path, f"optional-auto/majoras-mask-project-restoration/{name}")
    print(f"wrote {out}")


def main():
    parser = argparse.ArgumentParser(description="Check patches and build the zip")
    parser.add_argument("--dumps", type=Path)
    parser.add_argument("--out", type=Path, default=ROOT / "dist/3DS-Patcher.zip")
    args = parser.parse_args()
    files = sorted(PATCHES.glob("*/cheats.txt"))
    errors = [e for path in files for e in check_cheats(path)]
    errors += check_code_patches(args.dumps)
    if errors:
        sys.exit("\n".join(errors))
    print(f"{len(files)} cheat files are valid")
    build(args.out)


if __name__ == "__main__":
    main()
