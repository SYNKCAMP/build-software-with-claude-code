"""Copy in the project as it is at the end of a chapter.

Use it when you get stuck and want to go on to the next chapter:

    python checkpoint.py 9

It copies the files from checkpoints/ch09/ over your project.
It works the same on Windows, macOS and Linux.
"""

import shutil
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
CHECKPOINTS = PROJECT / "checkpoints"
DATABASE = PROJECT / "data" / "helpdesk.db"

# Files and folders a checkpoint never copies: your own setup and personal settings.
NEVER_COPY = {
    ".git",
    ".venv",
    "__pycache__",
    "helpdesk.db",
    "settings.local.json",
    "CLAUDE.local.md",
}


def available():
    """Return the chapter numbers that have a checkpoint."""
    if not CHECKPOINTS.is_dir():
        return []
    return sorted(
        int(p.name[2:]) for p in CHECKPOINTS.glob("ch[0-9][0-9]") if p.is_dir()
    )


def files_in(folder):
    """Return every file in the checkpoint folder that it may copy."""
    for path in sorted(folder.rglob("*")):
        parts = path.relative_to(folder).parts
        if path.is_file() and not NEVER_COPY.intersection(parts):
            yield path


def main():
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        print("Give the chapter number, for example: python checkpoint.py 9")
        return 1

    chapter = int(sys.argv[1])
    folder = CHECKPOINTS / f"ch{chapter:02d}"
    if not folder.is_dir():
        numbers = ", ".join(str(n) for n in available()) or "none yet"
        print(f"There is no checkpoint for chapter {chapter}. Checkpoints: {numbers}.")
        return 1

    changes = []
    for source in files_in(folder):
        target = PROJECT / source.relative_to(folder)
        if not target.exists() or target.read_bytes() != source.read_bytes():
            changes.append((source, target))

    if not changes:
        print(f"Your project already matches the end of chapter {chapter}.")
        return 0

    print(f"These files change to match the end of chapter {chapter}:")
    for _, target in changes:
        print(f"  {target.relative_to(PROJECT).as_posix()}")
    print("Any change you haven't committed in these files is lost.")
    if input("Type y and press Enter to go on: ").strip().lower() != "y":
        print("Nothing changed.")
        return 0

    for source, target in changes:
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)

    # The app builds a new database from data/tickets.json the next time it runs.
    # An old database can miss columns that later chapters add.
    if DATABASE.exists():
        DATABASE.unlink()

    print(f"Done. Your project matches the end of chapter {chapter}.")
    print("Files you added yourself are still there. Run git status to see them.")
    print("Next, run python -m pytest -q and compare the result with the chapter.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
