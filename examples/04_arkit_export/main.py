"""Export a sentence to an ARKit blendshape CSV for use in Unity / Unreal.

Run with:  python main.py
"""

from __future__ import annotations

import sys

from voxavatar import text_to_visemes
from voxavatar.visemes.arkit import to_arkit_frames, write_arkit_csv


def main() -> None:
    text = "welcome to the show"
    timeline = text_to_visemes(text)

    # In-memory: a list of {blendshape: weight} dicts, one per frame.
    frames = to_arkit_frames(timeline, fps=30)
    print(f"{len(frames)} frames at 30fps for {text!r}")
    # Show the busiest frame so you can see which blendshapes fire.
    busiest = max(frames, key=lambda f: sum(f.values()), default={})
    for name, weight in sorted(busiest.items(), key=lambda kv: -kv[1]):
        print(f"  {name:<20} {weight:.2f}")

    # On disk: a CSV with one row per frame, stable columns.
    if "--csv" in sys.argv:
        write_arkit_csv(timeline, sys.stdout, fps=30)


if __name__ == "__main__":
    main()
