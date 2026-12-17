"""Worst advice ever received, for a make.fun bounty.

Wing the presentation, and watch credibility take flight instead.
Revised: advice quoted first, cost lands in the final words.
"""
import os

ENTRY = (
    '"Just wing the presentation" — I did, and the only thing '
    "that took flight was my credibility."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 140
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
