#!/usr/bin/env python3
"""Toddler's one-line negotiation (max 120 chars)."""
import argparse, os
from pathlib import Path
LINE = ("I'll eat two peas, but the third is my friend now, so he gets "
        "a story, a blanket, and absolutely no peas.")
def main():
    p = argparse.ArgumentParser(description="Write the entry line.")
    p.add_argument("--output", default="/output/entry.txt")
    args = p.parse_args()
    assert LINE and "\n" not in LINE and "  " not in LINE and LINE == LINE.strip()
    assert LINE.isascii() and len(LINE) <= 120, len(LINE)
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(out, 0o644)
    print(LINE)
if __name__ == "__main__":
    main()
