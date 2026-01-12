import sys
import shutil
import os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor


def copy_file(file_path: Path, target_dir: Path):
    ext = file_path.suffix.lower().replace(".", "")
    if not ext:
        ext = "no_extension"

    dest_dir = target_dir / ext
    dest_dir.mkdir(parents=True, exist_ok=True)

    shutil.copy2(file_path, dest_dir / file_path.name)


def main():
    if len(sys.argv) < 2:
        print("Usage: python sort_files.py <source> [dist]")
        return

    source = Path(sys.argv[1])
    target = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("dist")

    if not source.exists():
        print("Source directory does not exist")
        return

    target.mkdir(exist_ok=True)

    with ThreadPoolExecutor(max_workers=8) as executor:
        for root, _, files in os.walk(source):
            for file in files:
                file_path = Path(root) / file
                executor.submit(copy_file, file_path, target)


if __name__ == "__main__":
    main()

