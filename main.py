from pathlib import Path
import os

ENTRY = "One star: Earth keeps its best views at the top of stairs made of more Earth."


def main():
    if not 1 <= len(ENTRY) <= 159:
        raise ValueError(f"entry must be 1-159 characters; got {len(ENTRY)}")
    if not ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one nonblank line")
    path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
