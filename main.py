"""make.fun entry: writes one text to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Hey Sam,\n\n"
    "I heard about the wallet. I'm sorry. That sick, hot feeling in your stomach right now? I know it. "
    "Mine was a fake airdrop link three years ago. I clicked, it drained, and I sat staring at my screen like it would undo itself.\n\n"
    "Here's the one thing I kept: the mistake cost you once. Panic costs you twice, and shame costs you every time you open the app. "
    "So don't trade your way out of it tonight. Close the laptop, eat something, sleep.\n\n"
    "You're not stupid. You're new, and being new is expensive exactly once. Slow down, ask before you click, and keep going.\n\n"
    "I'm around if you want to talk it through.\n\nLove,\nAlex"
)

LIMIT = 700


def main():
    text = ENTRY.strip()
    if not text or len(text) > LIMIT:
        raise SystemExit(f"entry length {len(text)} is outside 1..{LIMIT}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # the letter as written, under the 700-character cap
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
