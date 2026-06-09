"""Turn text into a viseme timeline and print it as a little ASCII piano-roll.

Run with:  python main.py "your text here"
"""

from __future__ import annotations

import sys

from voxavatar import text_to_visemes


def main() -> None:
    text = sys.argv[1] if len(sys.argv) > 1 else "hello world"
    timeline = text_to_visemes(text)
    print(f"{text!r} -> {len(timeline.visemes)} visemes, {timeline.duration_s:.2f}s\n")
    for v in timeline.visemes:
        bar = "#" * int(v.intensity * 20)
        print(f"{v.start_s:5.2f}s  {v.name:>3}  {bar}")


if __name__ == "__main__":
    main()
