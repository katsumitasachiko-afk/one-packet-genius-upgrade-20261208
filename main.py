import os
from pathlib import Path


ENTRY_TEXT = (
    "Toast a teaspoon of milk powder in butter until bronze, then whisk in the "
    "noodle broth; hazelnut steam, silky body and browned-dairy umami cling to "
    "every springy strand."
)


def main() -> None:
    script_directory = Path(__file__).resolve().parent
    if not script_directory.is_dir():
        raise RuntimeError("Unable to resolve the directory containing main.py.")

    if not 1 <= len(ENTRY_TEXT) <= 180:
        raise RuntimeError("The fixed entry must contain between 1 and 180 characters.")

    os.makedirs("/output", exist_ok=True)
    output_path = Path("/output/entry.txt")
    output_path.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
