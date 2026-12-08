#!/usr/bin/env python3
from pathlib import Path
import os

# ponytail: one static line; no generator needed
LINE = "Select the traffic light that has given up on you: we have never seen a bus stop with this much trust built on it."

def main() -> None:
    target = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    out = Path(target)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
# revision: tighten line, keep bus-stop mistrust straight-face voice
# revision2: README now documents ENTRY_OUT override; keep entry byte-identical
