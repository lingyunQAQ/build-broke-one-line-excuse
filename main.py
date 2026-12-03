"""The Build Broke: One-Line Excuse Contest — make.fun entry.

Grader runs: python3 -P -s /bot/main.py
It writes exactly one short line to /output/entry.txt.
No network, no extra files, no trailing newline.
To switch excuse, change EXCUSE to one of the lines in excuses.md.
"""
import os
from pathlib import Path

EXCUSE = "The build broke because my code worked on my machine — the server just couldn't handle that level of optimism."

def main() -> None:
    assert 1 <= len(EXCUSE) <= 140, f"excuse must be 1-140 chars, got {len(EXCUSE)}"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(EXCUSE, encoding="utf-8")
    os.chmod(entry, 0o644)

if __name__ == "__main__":
    main()
