"""Four Words, One Room: The Line You Said Out Loud.

Writes one text line (<=140 chars): a short context sentence, then one
line of direct speech said out loud in a room full of people and
immediately regretted. Stdlib only, deterministic, no network.
"""

import os
from pathlib import Path

TEXT = (
    'At my sister\'s wedding toast, glass raised, I said, '
    '"To the bride — and her ex, who couldn\'t make it."'
)


def main() -> None:
    text = TEXT.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry length {len(text)} out of range"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"chars: {len(text)}")


if __name__ == "__main__":
    main()
