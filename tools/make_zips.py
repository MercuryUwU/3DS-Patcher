#!/usr/bin/env python3
"""Rebuild the download for each game: games/<game>/<game>.zip holds its luma folder."""
import zipfile
from pathlib import Path

GAMES = Path(__file__).resolve().parent.parent / "games"

for game in sorted(p for p in GAMES.iterdir() if p.is_dir()):
    with zipfile.ZipFile(game / f"{game.name}.zip", "w", zipfile.ZIP_DEFLATED) as out:
        for path in sorted((game / "luma").rglob("*")):
            if path.is_file():
                # A fixed date keeps the zip identical when the patch has not changed.
                info = zipfile.ZipInfo(path.relative_to(game).as_posix(), (2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                out.writestr(info, path.read_bytes())
    print(f"{game.name}.zip")
