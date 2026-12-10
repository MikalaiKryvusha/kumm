#!/usr/bin/env python3
"""Build the selected Oblivion textures from extracted upstream IoStore files."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


REALISTIC = {
    ".utoc": "09ea6ed4c05f18b82fce1827012a6c8f35bb30ae2e8d04895adb93f1c2dc4fed",
    ".ucas": "6c447e3ce63f666724338ccd6ce3131ad2d86b7b97fb52d163b645c2ab17c1fd",
}
YOUNG = {
    ".utoc": "c3c04d53345014833efd1c74cfa6d5240778b4a8a794d61f48450cf97b207b51",
    ".ucas": "ea34b283f1baaceacec42299e9ccff8ed976b575ac59a781c8639df6abd775b9",
    ".pak": "db596d3375d5c8c601320b5f69d0d54125dce5a5bd449a8dd08926b878a7b892",
}
# Oblivion's humanoid body materials import both maps from the creature directory.
BODY_PREFIX = "../../../oblivionremastered/content/art/creatures/mehrunesdagon/"
BODY_NAMES = ("T_Mehrunes_Chest_DN", "T_Mehrunes_Leg_DN_01")
REALISTIC_STEM = "Realistic_Skin_p"
BODY_STEM = "KOMP_RealisticBody_P"
YOUNG_STEM = "pakchunk17-Windows_P"
CHUNK_ROW = re.compile(r"\s+([0-9a-f]{24})\s+([0-9a-f]{64})\s+(?:ExportBundleData|BulkData)\s+(\S+)$")


def checked_files(container, expected):
    files = [container.with_suffix(extension) for extension in expected]
    for path in files:
        with path.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        if digest != expected[path.suffix]:
            raise ValueError(f"Unexpected source digest for {path.name}: {digest}")
    return files


def run_retoc(retoc, *args):
    result = subprocess.run(
        [retoc, *args], check=True, stdout=subprocess.PIPE, text=True, encoding="utf-8",
        env={**os.environ, "RAYON_NUM_THREADS": "1"},
    )
    return result.stdout


def texture_chunks(retoc, container):
    rows = (CHUNK_ROW.search(line) for line in run_retoc(retoc, "list", "--hash", "--path", container).splitlines())
    return {row[3].lower(): (row[1], row[2]) for row in rows if row}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("retoc", type=Path)
    parser.add_argument("game_paks", type=Path, help="directory containing global.utoc and global.ucas")
    parser.add_argument("realistic", type=Path, help="original Realistic 1.0 .utoc")
    parser.add_argument("young", type=Path, help="original Young 1.4 .utoc")
    parser.add_argument("output", type=Path, help="new directory for the two complete container sets")
    args = parser.parse_args()
    output = args.output.resolve()

    try:
        if output.exists():
            raise ValueError(f"Output already exists: {output}")
        realistic_files = checked_files(args.realistic, REALISTIC)
        young_files = checked_files(args.young, YOUNG)
        original = texture_chunks(args.retoc, args.realistic)
        selected = {
            BODY_PREFIX + name.lower() + extension: original[BODY_PREFIX + name.lower() + extension]
            for name in BODY_NAMES for extension in (".uasset", ".ubulk")
        }

        with tempfile.TemporaryDirectory(prefix="komp-skin-", dir=output.parent) as temp:
            work = Path(temp)
            source = work / "source"
            source.mkdir()
            for file in realistic_files:
                shutil.copyfile(file, source / (REALISTIC_STEM + file.suffix))
            for name in ("global.utoc", "global.ucas"):
                shutil.copyfile(args.game_paks / name, source / name)
            legacy = work / "legacy"
            filters = [item for name in BODY_NAMES for item in ("--filter", name)]
            run_retoc(args.retoc, "to-legacy", "--no-shaders", *filters, source, legacy)

            ready = work / "ready"
            ready.mkdir()
            body = ready / (BODY_STEM + ".utoc")
            run_retoc(args.retoc, "to-zen", "--version", "UE5_3", "--no-parallel", legacy, body)
            run_retoc(args.retoc, "verify", body)
            run_retoc(args.retoc, "verify", args.young)
            if texture_chunks(args.retoc, body) != selected:
                raise ValueError("Rebuilt body chunks differ from the original allowlist")
            young = ready / (YOUNG_STEM + ".utoc")
            for file in young_files:
                shutil.copyfile(file, young.with_suffix(file.suffix))
            checked_files(young, YOUNG)
            expected_names = {stem + suffix for stem in (BODY_STEM, YOUNG_STEM) for suffix in YOUNG}
            observed_names = {file.name for file in ready.iterdir() if file.is_file() and file.stat().st_size > 0}
            if expected_names != observed_names:
                raise ValueError("Build requires a complete pak, utoc and ucas for each container")
            ready.rename(output)
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{error}\n")

    print(f"Built {output}: 2 original body textures and the unchanged Young 1.4 container")


if __name__ == "__main__":
    main()
