import os
from pathlib import Path


def findlib() -> Path:
    """Walk upwards until the directory contains 'Lib' directory."""
    path = Path(__file__)
    while True:
        path = path.parent
        if "Lib" in os.listdir(path):
            return path / "Lib"


def get_python_files(path: Path) -> tuple[Path, ...]:
    """Find all `.py` files in `path` and its subdirectories."""
    python_files = set()
    for root, _, files in os.walk(path):
        for filename in files:
            filepath = Path(root) / filename
            if filepath.suffix == ".py":
                python_files.add(filepath)
    return tuple(python_files)


def main():
    lib_path = findlib()
    files = get_python_files(lib_path)
    # TODO: read keywords and regexes from json
    # TODO: iterate over files and replace occurences of keywords


if __name__ == "__main__":
    main()
