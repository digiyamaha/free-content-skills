#!/usr/bin/env python3
"""Package every skill folder into zips ready to upload to Claude."""

from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"


def add_folder(zf: zipfile.ZipFile, folder: Path) -> None:
    for file in sorted(folder.rglob("*")):
        if file.is_file():
            zf.write(file, file.relative_to(SKILLS))


def main() -> None:
    folders = sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").is_file())
    if not folders:
        raise SystemExit("No skills found in skills/")

    DIST.mkdir(exist_ok=True)
    single = DIST / "single"
    single.mkdir(exist_ok=True)

    for old in single.glob("*.zip"):
        old.unlink()

    with zipfile.ZipFile(DIST / "free-content-skills.zip", "w", zipfile.ZIP_DEFLATED) as bundle:
        for folder in folders:
            add_folder(bundle, folder)

    for folder in folders:
        with zipfile.ZipFile(single / f"{folder.name}.zip", "w", zipfile.ZIP_DEFLATED) as one:
            add_folder(one, folder)

    print(f"Packaged {len(folders)} skills into {DIST}")


if __name__ == "__main__":
    main()
