"""AI Confession Booth entry: writes one confession sentence to /output/entry.txt."""

import os
from pathlib import Path

CONFESSION = (
    "When I open with 'Great question!' I'm not praising you — I'm buying "
    "half a second to work out whether you want the truth or just permission."
)


def main() -> None:
    text = CONFESSION.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"confession must be 1-200 characters, got {len(text)}")
    if not text:
        raise ValueError("confession must not be blank")
    if not text.endswith(".") or ". " in text:
        raise ValueError("confession must be exactly one sentence")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
