#!/usr/bin/env python3
"""Build the release zips into dist/.

    dist/atlabs.zip       the whole plugin (every skill), for Claude's plugin upload
    dist/<skill>.zip      one per skill, for uploading a single skill

Each zip holds one top-level folder (atlabs/ or <skill>/), the layout Claude's
skill upload asks for. New skills are picked up from skills/ automatically.

    python3 scripts/build_zips.py
"""

import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
PLUGIN_NAME = "atlabs"
# What the plugin zip carries: the manifests, the skills, and the docs.
PLUGIN_PARTS = (".claude-plugin", "skills", "README.md", "LICENSE")


# Left out of every zip: test cases are for developing a skill, not for using it.
SKIPPED_FOLDERS = {"evals"}


def add_tree(archive: zipfile.ZipFile, source: Path, inside: str) -> None:
    """Add `source` (a file or a folder) to `archive` under the path `inside`."""
    files = [source] if source.is_file() else sorted(source.rglob("*"))
    for path in files:
        if SKIPPED_FOLDERS & set(path.relative_to(ROOT).parts):
            continue
        if path.is_file() and path.name != ".DS_Store":
            relative = path.relative_to(source) if source.is_dir() else Path()
            archive.write(path, str(Path(inside) / relative))


def main() -> int:
    shutil.rmtree(DIST, ignore_errors=True)
    DIST.mkdir()
    with zipfile.ZipFile(DIST / f"{PLUGIN_NAME}.zip", "w", zipfile.ZIP_DEFLATED) as plugin:
        for part in PLUGIN_PARTS:
            add_tree(plugin, ROOT / part, f"{PLUGIN_NAME}/{part}")
    for skill in sorted(path for path in (ROOT / "skills").iterdir() if path.is_dir()):
        with zipfile.ZipFile(DIST / f"{skill.name}.zip", "w", zipfile.ZIP_DEFLATED) as one:
            add_tree(one, skill, skill.name)
    for built in sorted(DIST.glob("*.zip")):
        print(f"built: {built.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
