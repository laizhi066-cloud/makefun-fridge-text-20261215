"""Fridge texts at 3AM entry: one line to /output/entry.txt."""
from pathlib import Path

ENTRY = "You told your diet app I'm empty; I contain 2 cheesecakes and your secrets, so choose your next move carefully."


# 111 chars; the bounty caps entries at 160 characters, one line only.
def main():
    line = ENTRY.strip()
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
