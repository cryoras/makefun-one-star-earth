"""Write one line of 1-159 UTF-8 characters with no trailing newline.

The destination is /output/entry.txt, overridden by $OUTPUT_PATH.
"""

from pathlib import Path
import os

ENTRY = "One star: Earth keeps its best views at the top of stairs made of more Earth."


def validate_entry(entry):
    if not 1 <= len(entry) <= 159:
        raise ValueError(f"entry must be 1-159 characters; got {len(entry)}")
    if not entry.strip() or "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one nonblank line")


def main():
    validate_entry(ENTRY)
    path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
